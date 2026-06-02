#!/usr/bin/env python3
"""Enrich local paper records with optional adapter provenance.

Enrichment never upgrades arXiv-only records to accepted status and never uses
citation counts as a primary ranking signal.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from scripts.common import read_records, safe_cli, write_records
from scripts.search_sources import load_adapter, selected_sources
from sources.cache import SourceCache
from sources.errors import AdapterError
from sources.records import SourceQuery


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


def enrich(row: dict, source: str, normalized: dict) -> dict:
    row.setdefault("source_records", []).extend(normalized.get("source_records", []))
    if source == "dblp" and normalized.get("dblp_url"):
        row.setdefault("dblp_url", normalized["dblp_url"])
    if source == "acl" and normalized.get("acl_url"):
        row.setdefault("acl_url", normalized["acl_url"])
    if source == "openreview" and normalized.get("openreview_url"):
        row.setdefault("openreview_url", normalized["openreview_url"])
    if source == "cvf" and normalized.get("cvf_url"):
        row.setdefault("cvf_url", normalized["cvf_url"])
    if source == "arxiv" and normalized.get("arxiv_url"):
        row.setdefault("arxiv_url", normalized["arxiv_url"])
        row.setdefault("arxiv_support_status", "preprint_only")
        if not row.get("acceptance_verification_status") and not row.get("verification_status"):
            row["acceptance_verification_status"] = "preprint_only"
    if not row.get("authors") and normalized.get("authors"):
        row["authors"] = normalized["authors"]
    if not row.get("year") and normalized.get("year"):
        row["year"] = normalized["year"]
    if not row.get("venue") and normalized.get("venue"):
        row["venue"] = normalized["venue"]
    if not row.get("paper_type") and normalized.get("paper_type"):
        row["paper_type"] = normalized["paper_type"]
    if not row.get("title") and normalized.get("title"):
        row["title"] = normalized["title"]
    return row


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Enrich local paper records with adapter provenance and URLs.",
        epilog="Example: python scripts/enrich_papers.py candidates.json --sources dblp,arxiv -o enriched.json",
    )
    parser.add_argument("input")
    parser.add_argument("--sources", default="dblp,acl,openreview,cvf,arxiv")
    parser.add_argument("-o", "--output", default="enriched_papers.json")
    parser.add_argument("--no-cache", action="store_true")
    parser.add_argument("--refresh", action="store_true")
    args = parser.parse_args()

    cache = SourceCache(enabled=not args.no_cache, refresh=args.refresh)
    records = read_records(args.input)
    sources = selected_sources(args.sources)
    enriched: list[dict] = []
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
                    matches = adapter.search(SourceQuery(query=title, title=title, venue=venue if source != "arxiv" else "", year=year, limit=2))
                if matches:
                    out = enrich(out, source, adapter.normalize(matches[0]).to_dict())
            except AdapterError as exc:
                out.setdefault("adapter_warnings", []).append(exc.to_dict())
        enriched.append(out)

    write_records(enriched, args.output)
    print(f"Wrote {len(enriched)} enriched paper records to {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(safe_cli(main))
