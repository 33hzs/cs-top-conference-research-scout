#!/usr/bin/env python3
"""Score gap evidence records.

Usage:
  python scripts/score_gaps.py gaps.json -o scored_gaps.json

Sample input: gap records with supporting_papers, confidence_score, feasibility_score,
importance_score, and risk_level.
Sample output: same records plus gap_priority_score.
"""

from __future__ import annotations

import argparse
import re
from common import clamp, num, read_records, safe_cli, write_records


def parse_supporting_papers(value) -> list[str]:
    """Return a clean list of supporting paper IDs/titles.

    Empty strings, placeholder blanks, and missing values count as zero.
    Separators supported: comma, semicolon, newline, and pipe.
    """
    if value is None:
        return []
    if isinstance(value, list):
        raw_items = value
    else:
        text = str(value).strip()
        if not text:
            return []
        raw_items = re.split(r"[,;|\n]+", text)
    papers = []
    for item in raw_items:
        cleaned = str(item).strip()
        if cleaned and cleaned not in {"-", "NA", "N/A", "none", "None", "null"}:
            papers.append(cleaned)
    return papers


def score_gap(row: dict) -> dict:
    confidence = num(row.get("confidence_score"), 50)
    supporting_papers = parse_supporting_papers(row.get("supporting_papers") or row.get("Supporting papers"))
    support_count = len(supporting_papers)
    support = min(20, 7 * support_count)
    feasibility = num(row.get("feasibility_score"), 60) * 0.25
    importance = num(row.get("importance_score"), 60) * 0.25
    risk_text = str(row.get("risk_level", "")).lower()
    risk_penalty = 15 if "high" in risk_text else 7 if "medium" in risk_text else 2
    if support_count == 0:
        row["gap_warning"] = "No supporting papers; do not rank as evidence-backed."
        evidence_penalty = 25
    elif support_count == 1:
        row["gap_warning"] = "Only one supporting paper; mark as low-evidence."
        evidence_penalty = 8
    else:
        row["gap_warning"] = ""
        evidence_penalty = 0
    row["support_count"] = support_count
    row["evidence_backed"] = support_count >= 2
    row["gap_priority_score"] = round(clamp(confidence * 0.25 + support + feasibility + importance - risk_penalty - evidence_penalty), 1)
    return row


def sort_key(row: dict) -> tuple:
    return (bool(row.get("evidence_backed")), num(row.get("gap_priority_score")), num(row.get("support_count")))


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Score local Gap Evidence Matrix records with conservative priority heuristics.",
        epilog="Example: python scripts/score_gaps.py gaps.json -o scored_gaps.json",
    )
    parser.add_argument("input")
    parser.add_argument("-o", "--output", default="scored_gaps.json")
    args = parser.parse_args()
    records = sorted((score_gap(r) for r in read_records(args.input)), key=sort_key, reverse=True)
    write_records(records, args.output)
    print(f"Wrote {len(records)} scored gaps to {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(safe_cli(main))
