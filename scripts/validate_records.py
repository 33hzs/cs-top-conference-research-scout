#!/usr/bin/env python3
"""Validate local paper/provenance records without external dependencies.

Usage:
  python scripts/validate_records.py tests/adapter_live_smoke/adapter_live_smoke_records.json
  python scripts/validate_records.py tests/adapter_workflow_integration/adapter_workflow_verified.json
  python scripts/validate_records.py tests/adapter_workflow_integration/adapter_workflow_enriched.json
  python scripts/validate_records.py tests/adapter_workflow_integration/adapter_workflow_scored_papers.json

The validator checks schema drift and evidence hygiene. It does not prove that a
paper is correct, accepted, reproducible, or publication-ready.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

from common import read_records, safe_cli


CORE_FIELDS = ["title", "year", "venue", "paper_type", "acceptance_verification_status"]
PROVENANCE_FIELDS = [
    "source_name",
    "source_url",
    "retrieved_at",
    "source_trust_level",
    "fields_verified",
    "fields_uncertain",
    "notes",
]
LIST_FIELDS = {"source_records", "provenance", "verified_fields", "uncertain_fields", "fields_verified", "fields_uncertain"}
ACCEPTED_STATUSES = {"verified", "accepted", "main_conference_verified"}
PARTIAL_STATUSES = {"partially_verified", "uncertain", "preprint_only", "rejected", "unverified", ""}
NON_MAIN_TYPES = ["findings", "demo", "workshop", "preprint", "arxiv"]


def text(value: Any) -> str:
    return str(value or "").strip()


def lower(value: Any) -> str:
    return text(value).lower()


def as_list(value: Any) -> list[Any]:
    if value is None or value == "":
        return []
    if isinstance(value, list):
        return value
    return [value]


def issue(severity: str, index: int, field: str, message: str) -> dict[str, Any]:
    return {"severity": severity, "record_index": index, "field": field, "message": message}


def provenance_entries(row: dict[str, Any]) -> list[dict[str, Any]]:
    entries = row.get("source_records")
    if entries is None:
        entries = row.get("provenance")
    if not isinstance(entries, list):
        return []
    return [entry for entry in entries if isinstance(entry, dict)]


def source_names(row: dict[str, Any]) -> set[str]:
    names = {lower(entry.get("source_name")) for entry in provenance_entries(row)}
    for key, source in [
        ("acl_url", "acl"),
        ("openreview_url", "openreview"),
        ("cvf_url", "cvf"),
        ("dblp_url", "dblp"),
        ("arxiv_url", "arxiv"),
    ]:
        if row.get(key):
            names.add(source)
    return {name for name in names if name}


def has_official_non_arxiv_evidence(row: dict[str, Any]) -> bool:
    official_url = lower(row.get("official_url"))
    if official_url and "arxiv.org" not in official_url:
        return True
    for entry in provenance_entries(row):
        source = lower(entry.get("source_name"))
        trust = lower(entry.get("source_trust_level"))
        if source in {"acl", "openreview", "cvf"} and trust in {"official_proceedings", "official_review_platform"}:
            return True
    return False


def is_arxiv_only(row: dict[str, Any]) -> bool:
    names = source_names(row)
    if "arxiv" not in names and "arxiv" not in lower(row.get("venue")) and "preprint" not in lower(row.get("paper_type")):
        return False
    return not has_official_non_arxiv_evidence(row)


def severity_for_missing(strict: bool, allow_partial: bool) -> str:
    if strict and not allow_partial:
        return "error"
    return "warning"


def validate_provenance(row: dict[str, Any], index: int, strict: bool, allow_partial: bool) -> list[dict[str, Any]]:
    issues: list[dict[str, Any]] = []
    entries = provenance_entries(row)
    if not entries:
        issues.append(issue(severity_for_missing(strict, allow_partial), index, "source_records", "Missing source_records/provenance; partial records should preserve provenance when available."))
        return issues
    for p_index, entry in enumerate(entries):
        for field in PROVENANCE_FIELDS:
            if field not in entry or entry.get(field) in (None, ""):
                issues.append(issue(severity_for_missing(strict, allow_partial), index, f"source_records[{p_index}].{field}", "Missing provenance field."))
        for field in ["fields_verified", "fields_uncertain"]:
            if field in entry and not isinstance(entry.get(field), list):
                issues.append(issue("error", index, f"source_records[{p_index}].{field}", "Provenance field must be a list."))
    return issues


def validate_record(row: dict[str, Any], index: int, strict: bool, allow_partial: bool) -> list[dict[str, Any]]:
    issues: list[dict[str, Any]] = []
    status = lower(row.get("acceptance_verification_status") or row.get("verification_status"))
    paper_type = lower(row.get("paper_type"))

    for field in CORE_FIELDS:
        if not row.get(field):
            issues.append(issue(severity_for_missing(strict, allow_partial), index, field, "Missing paper field; partial records are allowed only when uncertainty remains explicit."))

    for field in ["verified_fields", "uncertain_fields"]:
        if field not in row:
            issues.append(issue(severity_for_missing(strict, allow_partial), index, field, "Missing field list; validation expects uncertainty and verification lists to survive workflow steps."))
        elif not isinstance(row.get(field), list):
            issues.append(issue("error", index, field, "Field must be a list."))

    if not row.get("notes") and not row.get("verification_notes"):
        issues.append(issue("warning", index, "notes", "Missing notes/verification_notes; human-readable uncertainty context is recommended."))

    issues.extend(validate_provenance(row, index, strict, allow_partial))

    if is_arxiv_only(row) and (status in ACCEPTED_STATUSES or "main" in paper_type or "conference" in paper_type):
        issues.append(issue("error", index, "acceptance_verification_status", "arXiv-only/preprint record is upgraded to accepted/main conference without independent verification."))

    if "dblp" in source_names(row) and not has_official_non_arxiv_evidence(row) and status in ACCEPTED_STATUSES:
        issues.append(issue("warning", index, "acceptance_verification_status", "DBLP metadata-only evidence should not be treated as fully verified accepted status."))

    if any(marker in paper_type for marker in ["findings", "demo", "workshop"]) and status in ACCEPTED_STATUSES:
        issues.append(issue("warning", index, "paper_type", "Findings/demo/workshop record is fully verified; ensure it is not being treated as main conference."))

    if "main_conference_status" in as_list(row.get("uncertain_fields")) and status in ACCEPTED_STATUSES:
        issues.append(issue("warning", index, "uncertain_fields", "Record has uncertain main_conference_status but is marked fully verified."))

    if row.get("screening_score") is not None or row.get("category") is not None:
        if not provenance_entries(row):
            issues.append(issue("error" if strict else "warning", index, "source_records", "Scored record is missing provenance after scoring."))
        if not status:
            issues.append(issue("warning", index, "acceptance_verification_status", "Scored record is missing acceptance status."))
        if not row.get("uncertain_fields"):
            issues.append(issue("warning", index, "uncertain_fields", "Scored record has no uncertain_fields; check that uncertainty was not erased."))

    return issues


def validate_records(records: list[dict[str, Any]], strict: bool = False, allow_partial: bool = True) -> dict[str, Any]:
    issues: list[dict[str, Any]] = []
    for index, row in enumerate(records):
        if not isinstance(row, dict):
            issues.append(issue("error", index, "record", "Record must be an object."))
            continue
        issues.extend(validate_record(row, index, strict, allow_partial))
    errors = [item for item in issues if item["severity"] == "error"]
    warnings = [item for item in issues if item["severity"] == "warning"]
    return {
        "record_count": len(records),
        "error_count": len(errors),
        "warning_count": len(warnings),
        "errors": errors,
        "warnings": warnings,
        "ok": not errors,
    }


def render_text(result: dict[str, Any]) -> str:
    lines = [
        f"records: {result['record_count']}",
        f"errors: {result['error_count']}",
        f"warnings: {result['warning_count']}",
    ]
    for label in ["errors", "warnings"]:
        if result[label]:
            lines.append("")
            lines.append(label.upper())
            for item in result[label]:
                lines.append(f"- record {item['record_index']} {item['field']}: {item['message']}")
    lines.append("")
    lines.append("PASS" if result["ok"] else "FAIL")
    return "\n".join(lines) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Validate paper records and source provenance without network access.",
        epilog="Example: python scripts/validate_records.py tests/adapter_workflow_integration/adapter_workflow_scored_papers.json --format text",
    )
    parser.add_argument("input")
    parser.add_argument("--strict", action="store_true", help="Treat missing schema/provenance fields as errors.")
    parser.add_argument("--allow-partial", action="store_true", help="Allow uncertain/partial records when labeled. Default: enabled unless --strict is used.")
    parser.add_argument("-o", "--output", default="")
    parser.add_argument("--format", choices=["text", "json"], default="text")
    args = parser.parse_args()

    records = read_records(args.input)
    allow_partial = args.allow_partial or not args.strict
    result = validate_records(records, strict=args.strict, allow_partial=allow_partial)
    rendered = json.dumps(result, indent=2, ensure_ascii=False) + "\n" if args.format == "json" else render_text(result)
    if args.output:
        Path(args.output).write_text(rendered, encoding="utf-8")
    else:
        print(rendered, end="")
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(safe_cli(main))
