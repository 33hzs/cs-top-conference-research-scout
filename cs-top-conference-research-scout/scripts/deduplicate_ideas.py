#!/usr/bin/env python3
"""Merge near-duplicate idea seeds using simple token overlap.

Usage:
  python scripts/deduplicate_ideas.py idea_seeds.json -o merged_ideas.json

Sample input: paper-level idea seeds with seed_id, seed_title, source_gap,
source_papers, hypothesis, and idea_type.
Sample output: merged topic-level idea drafts preserving seed IDs and sources.
"""

from __future__ import annotations

import argparse
import re
from common import read_records, safe_cli, write_records


def tokens(text: str) -> set[str]:
    return {t for t in re.findall(r"[a-z0-9]+", text.lower()) if len(t) > 2}


def similarity(a: dict, b: dict) -> float:
    ta = tokens(" ".join(str(a.get(k, "")) for k in ["seed_title", "title", "hypothesis", "idea_type"]))
    tb = tokens(" ".join(str(b.get(k, "")) for k in ["seed_title", "title", "hypothesis", "idea_type"]))
    if not ta or not tb:
        return 0.0
    return len(ta & tb) / len(ta | tb)


def merge_group(group: list[dict], index: int) -> dict:
    first = group[0]
    manual_review = len(group) > 1
    return {
        "idea_id": f"I{index:02d}",
        "title": first.get("seed_title") or first.get("title") or "Merged research idea",
        "type": first.get("idea_type") or first.get("type", ""),
        "core_hypothesis": first.get("hypothesis", ""),
        "source_gap": "; ".join(sorted({str(g.get("source_gap", "")) for g in group if g.get("source_gap")})),
        "supporting_papers": "; ".join(sorted({str(g.get("source_papers", g.get("source paper(s)", ""))) for g in group if g.get("source_papers") or g.get("source paper(s)")})),
        "merged_seed_ids": "; ".join(str(g.get("seed_id", g.get("Seed ID", ""))) for g in group),
        "manual_review_required": manual_review,
        "deduplication_method": "token_overlap_not_semantic",
        "notes": f"Merged {len(group)} seed(s) using token overlap only. Manual review is required before treating this as semantic deduplication.",
    }


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Merge near-duplicate local idea seeds using token overlap.",
        epilog="Example: python scripts/deduplicate_ideas.py idea_seeds.json -o merged_ideas.json --threshold 0.45",
    )
    parser.add_argument("input")
    parser.add_argument("-o", "--output", default="merged_ideas.json")
    parser.add_argument("--threshold", type=float, default=0.45)
    args = parser.parse_args()
    seeds = read_records(args.input)
    groups: list[list[dict]] = []
    for seed in seeds:
        for group in groups:
            if similarity(seed, group[0]) >= args.threshold:
                group.append(seed)
                break
        else:
            groups.append([seed])
    merged = [merge_group(group, i + 1) for i, group in enumerate(groups)]
    write_records(merged, args.output)
    print(f"Merged {len(seeds)} seeds into {len(merged)} ideas at {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(safe_cli(main))
