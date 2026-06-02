#!/usr/bin/env python3
"""Normalize paper records.

Usage:
  python scripts/normalize_papers.py raw_papers.csv -o normalized_papers.json

Input: JSON, JSONL, CSV, or Markdown table.
Output: JSON or CSV with the standard candidate paper schema.

Sample input CSV:
  Title,Year,Venue,Paper type,Source URL
  Example paper,2025,ICLR,main conference,https://example.org/source

Sample output JSON fields include:
  paper_id, title, source_name, source_url, retrieval_date, verified_fields,
  uncertain_fields, verification_status, code_verification_status.
"""

from __future__ import annotations

import argparse
from common import read_records, safe_cli, write_records


FIELDS = [
    "paper_id", "title", "authors", "year", "venue", "venue_tier", "paper_type",
    "source_name", "source_url", "retrieval_date", "official_url", "arxiv_url",
    "code_url", "code_verification_status", "project_page", "verified_fields",
    "uncertain_fields",
    "dataset", "task", "method_family", "key_contribution", "main_results",
    "code_availability", "data_availability", "relevance_score", "screening_score",
    "category", "reason", "verification_status", "notes",
]


ALIASES = {
    "Paper ID": "paper_id", "Title": "title", "Authors": "authors", "Year": "year",
    "Venue": "venue", "Venue tier": "venue_tier", "Paper type": "paper_type",
    "Source name": "source_name", "Source URL": "source_url", "Retrieval date": "retrieval_date",
    "Official URL": "official_url", "arXiv URL": "arxiv_url",
    "GitHub / code URL": "code_url", "Code URL": "code_url",
    "Code verification status": "code_verification_status", "Project page": "project_page",
    "Verified fields": "verified_fields", "Uncertain fields": "uncertain_fields",
    "Dataset": "dataset", "Task": "task", "Method family": "method_family",
    "Key contribution": "key_contribution", "Main results": "main_results",
    "Code availability": "code_availability", "Data availability": "data_availability",
    "Relevance score": "relevance_score", "Screening score": "screening_score",
    "Category": "category", "Reason for inclusion or exclusion": "reason",
    "Verification status": "verification_status", "Notes": "notes",
}


def normalize(row: dict, index: int) -> dict:
    mapped = {ALIASES.get(k, k).strip().lower().replace(" ", "_"): v for k, v in row.items()}
    out = {field: mapped.get(field, "") for field in FIELDS}
    if not out["paper_id"]:
        out["paper_id"] = f"P{index:02d}"
    if not out["verification_status"]:
        out["verification_status"] = "unverified"
    if out["code_url"] and not out["code_verification_status"]:
        out["code_verification_status"] = "unverified"
    if out["source_url"] and not out["source_name"]:
        out["source_name"] = "unspecified"
    return out


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Normalize local paper records while preserving provenance fields.",
        epilog="Example: python scripts/normalize_papers.py raw_papers.csv -o normalized_papers.json",
    )
    parser.add_argument("input")
    parser.add_argument("-o", "--output", default="normalized_papers.json")
    args = parser.parse_args()
    records = [normalize(row, i + 1) for i, row in enumerate(read_records(args.input))]
    write_records(records, args.output)
    print(f"Wrote {len(records)} normalized papers to {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(safe_cli(main))
