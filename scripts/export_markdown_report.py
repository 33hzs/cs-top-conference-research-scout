#!/usr/bin/env python3
"""Export a Markdown research scout report from local analysis tables.

Usage:
  python scripts/export_markdown_report.py --papers scored_papers.json --gaps scored_gaps.json --ideas ranked_ideas.json -o final_report.md

Sample output: Markdown report skeleton with populated summary tables.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from common import read_records, safe_cli


URL_FIELDS = ["official_url", "dblp_url", "acl_url", "openreview_url", "cvf_url", "arxiv_url", "code_url"]
CAUTION_TYPES = ["findings", "demo", "workshop", "preprint", "arxiv", "metadata"]


def as_list(value) -> list:
    if value is None or value == "":
        return []
    if isinstance(value, list):
        return value
    return [value]


def cell(value) -> str:
    if isinstance(value, list):
        value = ", ".join(str(x) for x in value)
    if isinstance(value, dict):
        value = json.dumps(value, ensure_ascii=False)
    return str(value or "").replace("|", "/").replace("\n", " ").strip()


def table(records: list[dict], fields: list[str]) -> str:
    if not records:
        return "_No records provided._\n"
    lines = ["| " + " | ".join(fields) + " |", "|" + "|".join(["---"] * len(fields)) + "|"]
    for row in records:
        lines.append("| " + " | ".join(cell(row.get(f, "")) for f in fields) + " |")
    return "\n".join(lines) + "\n"


def provenance_entries(row: dict) -> list[dict]:
    entries = row.get("source_records") or row.get("provenance") or []
    return [entry for entry in entries if isinstance(entry, dict)]


def provenance_summary(row: dict) -> str:
    entries = provenance_entries(row)
    if not entries:
        return "No provenance recorded"
    seen = []
    for entry in entries:
        source = cell(entry.get("source_name"))
        trust = cell(entry.get("source_trust_level"))
        url = cell(entry.get("source_url"))
        label = f"{source} ({trust})" if trust else source
        if url:
            label = f"{label}: {url}"
        if label and label not in seen:
            seen.append(label)
    return "; ".join(seen[:3])


def link_summary(row: dict) -> str:
    parts = []
    for field in URL_FIELDS:
        if row.get(field):
            parts.append(f"{field}: {row[field]}")
    return "; ".join(parts)


def caution_label(row: dict) -> str:
    status = str(row.get("acceptance_verification_status") or row.get("verification_status") or "").lower()
    paper_type = str(row.get("paper_type") or "").lower()
    source_names = " ".join(str(entry.get("source_name", "")).lower() for entry in provenance_entries(row))
    if status == "preprint_only" or "preprint" in paper_type or "arxiv" in paper_type:
        return "preprint-only; not accepted without independent verification"
    if status == "partially_verified" and ("dblp" in source_names or "metadata" in paper_type):
        return "metadata/partial verification; acceptance remains cautious"
    if any(marker in paper_type for marker in ["findings", "demo", "workshop"]):
        return "non-main paper type; do not treat as main-conference evidence"
    if status in {"uncertain", "unverified", ""}:
        return "uncertain verification"
    return ""


def prepare_paper_rows(papers: list[dict]) -> list[dict]:
    rows = []
    for row in papers:
        out = dict(row)
        out["acceptance_verification_status"] = out.get("acceptance_verification_status") or out.get("verification_status", "")
        out["provenance_summary"] = provenance_summary(out)
        out["verified_fields"] = ", ".join(str(x) for x in as_list(out.get("verified_fields")))
        out["uncertain_fields"] = ", ".join(str(x) for x in as_list(out.get("uncertain_fields")))
        out["source_links"] = link_summary(out)
        out["caution"] = caution_label(out)
        out["notes"] = out.get("verification_notes") or out.get("notes") or ""
        out["code_verification_status"] = out.get("code_verification_status") or ("unverified" if out.get("code_url") else "")
        rows.append(out)
    return rows


def provenance_section(papers: list[dict], verbose: bool) -> str:
    if not papers:
        return "_No paper provenance provided._\n"
    lines = []
    for row in papers:
        label = row.get("paper_id") or row.get("title") or "paper"
        lines.append(f"### {label}")
        lines.append(f"- Provenance: {provenance_summary(row)}")
        if row.get("uncertain_fields"):
            lines.append(f"- Uncertain fields: {cell(row.get('uncertain_fields'))}")
        caution = caution_label(row)
        if caution:
            lines.append(f"- Caution: {caution}")
        if row.get("adapter_warnings"):
            lines.append(f"- Warnings: {cell(row.get('adapter_warnings'))}")
        if verbose:
            entries = provenance_entries(row)
            if entries:
                lines.append("- Detailed source records:")
                for entry in entries:
                    lines.append(f"  - `{cell(entry.get('source_name'))}` {cell(entry.get('source_url'))}; verified={cell(entry.get('fields_verified'))}; uncertain={cell(entry.get('fields_uncertain'))}; notes={cell(entry.get('notes'))}")
        lines.append("")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Export a Markdown research scout report from local analysis tables.",
        epilog="Example: python scripts/export_markdown_report.py --papers scored_papers.json --gaps scored_gaps.json --ideas ranked_ideas.json -o final_report.md",
    )
    parser.add_argument("--papers")
    parser.add_argument("--gaps")
    parser.add_argument("--ideas")
    parser.add_argument("--show-provenance", action="store_true", default=True, help="Include compact provenance and uncertainty summaries for paper records.")
    parser.add_argument("--verbose-provenance", action="store_true", help="Include detailed source record summaries.")
    parser.add_argument("-o", "--output", default="final_report.md")
    args = parser.parse_args()

    papers = read_records(args.papers) if args.papers else []
    gaps = read_records(args.gaps) if args.gaps else []
    ideas = read_records(args.ideas) if args.ideas else []
    paper_rows = prepare_paper_rows(papers)

    text = [
        "# Final Research Scout Report",
        "",
        "> This report is a research-scouting artifact. Provenance summaries help evidence hygiene, but they do not prove publication-grade correctness. Human verification against official sources and paper reading remain required.",
        "",
        "## 1. Research Scope and Assumptions",
        "_Fill in topic, venues, years, inclusion rules, and constraints._",
        "",
        "## 2. Search Strategy and Sources",
        "_Fill in source priority and search queries. Preserve provenance._",
        "",
        "## 3. Candidate Paper Pool",
        table(paper_rows, ["paper_id", "title", "year", "venue", "paper_type", "acceptance_verification_status", "screening_score", "category", "caution"]),
        "## 3.1 Source And Verification Summary",
        table(paper_rows, ["paper_id", "provenance_summary", "verified_fields", "uncertain_fields", "source_links", "code_verification_status", "notes"]),
        "## 4. Research Gap Evidence Matrix",
        table(gaps, ["gap_id", "gap_title", "gap_type", "gap_priority_score", "confidence_score", "risk_level"]),
        "## 5. Merged Final Research Ideas",
        table(ideas, ["rank", "idea_id", "title", "overall_score", "recommendation_status"]),
        "## 6. Minimum Viable Experiment Plan",
        "_Define the first experiment, validation result, and kill result._",
        "",
        "## 7. Risk Analysis",
        "_List technical, data, compute, novelty, and evaluation risks._",
        "",
        "## 8. PPT Outline",
        "_Generate with build_ppt_outline.py or fill from template._",
        "",
        "## 9. References and Source Links",
        provenance_section(paper_rows, args.verbose_provenance) if args.show_provenance or args.verbose_provenance else "_List verified sources._\n",
        "",
        "## 10. Uncertainty / Verification Checklist",
        "- [ ] Accepted venue verified",
        "- [ ] arXiv-only papers labeled as preprints",
        "- [ ] Code links checked",
        "- [ ] Dataset availability checked",
        "- [ ] Major claims tied to sources",
    ]
    Path(args.output).write_text("\n".join(text) + "\n", encoding="utf-8")
    print(f"Wrote report to {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(safe_cli(main))
