#!/usr/bin/env python3
"""Verify local paper records with optional trusted adapters.

arXiv can only add preprint support. Adapter failures preserve input records.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from scripts.common import read_records, safe_cli, write_records
from scripts.search_sources import ADAPTERS, load_adapter, selected_sources
from sources.cache import SourceCache
from sources.errors import AdapterError
from sources.records import SourceQuery


OFFICIAL_SOURCES = {"acl", "openreview", "cvf"}
METADATA_SOURCES = {"dblp"}
PREPRINT_SOURCES = {"arxiv"}


def source_identifier(row: dict, source: str) -> str:
    """Prefer source-specific URLs/IDs when the input already has them."""
    direct = str(row.get(f"{source}_url") or "")
    official = str(row.get("official_url") or "")
    if direct:
        return direct
    if source == "acl" and "aclanthology.org" in official:
        return official
    if source == "openreview" and "openreview.net" in official:
        return official
    if source == "cvf" and "openaccess.thecvf.com" in official:
        return official
    if source == "arxiv" and "arxiv.org" in official:
        return official
    if source == "dblp" and "dblp.org" in official:
        return official
    return ""


def merge_verification(row: dict, source: str, normalized: dict, strict: bool) -> dict:
    status = normalized.get("acceptance_verification_status", "uncertain")
    provenance = row.setdefault("source_records", [])
    provenance.extend(normalized.get("source_records", []))
    for field in ["authors", "year", "venue", "paper_type"]:
        if not row.get(field) and normalized.get(field):
            row[field] = normalized[field]
    row.setdefault("verified_fields", [])
    for field in normalized.get("verified_fields", []):
        if field not in row["verified_fields"]:
            row["verified_fields"].append(field)
    row.setdefault("uncertain_fields", [])
    for field in normalized.get("uncertain_fields", []):
        if field not in row["uncertain_fields"]:
            row["uncertain_fields"].append(field)
    notes = [str(row.get("verification_notes") or row.get("notes") or "")]
    if normalized.get("notes"):
        notes.append(f"{source}: {normalized['notes']}")
    row["verification_notes"] = " | ".join(n for n in notes if n)

    if source in PREPRINT_SOURCES:
        row.setdefault("arxiv_url", normalized.get("arxiv_url", ""))
        row.setdefault("arxiv_support_status", "preprint_only")
        if not row.get("acceptance_verification_status") and not row.get("verification_status"):
            row["acceptance_verification_status"] = "preprint_only"
        return row

    if source in METADATA_SOURCES:
        row.setdefault("dblp_url", normalized.get("dblp_url", ""))
        if not row.get("acceptance_verification_status"):
            row["acceptance_verification_status"] = "partially_verified"
        return row

    current = str(row.get("acceptance_verification_status") or row.get("verification_status") or "uncertain")
    if status == "verified":
        row["acceptance_verification_status"] = "verified"
        row["official_url"] = normalized.get("official_url") or row.get("official_url", "")
    elif strict and current == "verified" and status in {"uncertain", "rejected"}:
        row["acceptance_verification_status"] = "partially_verified"
        row.setdefault("uncertain_fields", []).append(f"{source}_conflict")
    elif current in {"", "uncertain", "unverified"}:
        row["acceptance_verification_status"] = status
    return row


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Verify local paper records with optional source adapters.",
        epilog="Example: python scripts/verify_papers.py candidates.json --sources dblp,acl,openreview,cvf -o verified.json",
    )
    parser.add_argument("input")
    parser.add_argument("--sources", default="dblp,acl,openreview,cvf,arxiv")
    parser.add_argument("-o", "--output", default="verified_papers.json")
    parser.add_argument("--no-cache", action="store_true")
    parser.add_argument("--refresh", action="store_true")
    parser.add_argument("--strict", action="store_true")
    args = parser.parse_args()

    cache = SourceCache(enabled=not args.no_cache, refresh=args.refresh)
    records = read_records(args.input)
    sources = selected_sources(args.sources)
    verified: list[dict] = []
    for row in records:
        out = dict(row)
        title = str(row.get("title") or row.get("Title") or "")
        venue = str(row.get("venue") or row.get("Venue") or "")
        year = str(row.get("year") or row.get("Year") or "")
        for source in sources:
            adapter = load_adapter(source, cache, 20)
            try:
                identifier = source_identifier(row, source)
                if identifier:
                    match = adapter.lookup(identifier)
                    matches = [match] if match else []
                else:
                    matches = adapter.search(SourceQuery(query=title, title=title, venue=venue if source != "arxiv" else "", year=year, limit=3))
                if not matches:
                    out.setdefault("adapter_warnings", []).append({"source": source, "category": "no_match"})
                    continue
                normalized = adapter.normalize(matches[0]).to_dict()
                out = merge_verification(out, source, normalized, args.strict)
            except AdapterError as exc:
                out.setdefault("adapter_warnings", []).append(exc.to_dict())
        verified.append(out)

    write_records(verified, args.output)
    print(f"Wrote {len(verified)} verified paper records to {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(safe_cli(main))
