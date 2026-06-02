#!/usr/bin/env python3
"""Score and rank final research ideas.

Usage:
  python scripts/score_ideas.py ideas.json -o ranked_ideas.json

Sample input: merged idea records with rubric fields scored 0-100.
Sample output: ranked records with overall_score and recommendation_status.
"""

from __future__ import annotations

import argparse
from common import clamp, num, read_records, safe_cli, write_records


WEIGHTS = {
    "hypothesis_clarity": 8, "evidence_support": 10, "novelty": 7, "non_triviality": 7,
    "feasibility": 12, "dataset_availability": 9, "baseline_clarity": 8,
    "evaluation_clarity": 9, "compute_affordability": 8, "implementation_cost": 6,
    "alignment": 5, "publication_potential": 6, "risk_level": 4, "expected_contribution": 1,
}


def score_idea(row: dict) -> dict:
    total = 0.0
    for key, weight in WEIGHTS.items():
        value = num(row.get(key), 60)
        if key == "risk_level":
            text = str(row.get(key, "")).lower()
            value = 90 if "low" in text else 60 if "medium" in text else 30 if "high" in text else value
        total += clamp(value, 0, 100) / 100 * weight
    row["overall_score"] = round(total, 1)
    if total >= 80:
        row["recommendation_status"] = "Top recommendation"
    elif total >= 65:
        row["recommendation_status"] = "Promising"
    elif total >= 50:
        row["recommendation_status"] = "Needs refinement"
    else:
        row["recommendation_status"] = "Reject or defer"
    return row


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Score and rank merged research ideas with the default 100-point rubric.",
        epilog="Example: python scripts/score_ideas.py merged_ideas.json -o ranked_ideas.json",
    )
    parser.add_argument("input")
    parser.add_argument("-o", "--output", default="ranked_ideas.json")
    args = parser.parse_args()
    records = sorted((score_idea(r) for r in read_records(args.input)), key=lambda x: x["overall_score"], reverse=True)
    for i, row in enumerate(records, 1):
        row["rank"] = i
    write_records(records, args.output)
    print(f"Wrote {len(records)} ranked ideas to {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(safe_cli(main))
