#!/usr/bin/env python3
"""Export a Markdown research scout report from local analysis tables.

Usage:
  python scripts/export_markdown_report.py --papers scored_papers.json --gaps scored_gaps.json --ideas ranked_ideas.json -o final_report.md

Sample output: Markdown report skeleton with populated summary tables.
"""

from __future__ import annotations

import argparse
from pathlib import Path
from common import read_records, safe_cli


def table(records: list[dict], fields: list[str]) -> str:
    if not records:
        return "_No records provided._\n"
    lines = ["| " + " | ".join(fields) + " |", "|" + "|".join(["---"] * len(fields)) + "|"]
    for row in records:
        lines.append("| " + " | ".join(str(row.get(f, "")).replace("|", "/") for f in fields) + " |")
    return "\n".join(lines) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Export a Markdown research scout report from local analysis tables.",
        epilog="Example: python scripts/export_markdown_report.py --papers scored_papers.json --gaps scored_gaps.json --ideas ranked_ideas.json -o final_report.md",
    )
    parser.add_argument("--papers")
    parser.add_argument("--gaps")
    parser.add_argument("--ideas")
    parser.add_argument("-o", "--output", default="final_report.md")
    args = parser.parse_args()

    papers = read_records(args.papers) if args.papers else []
    gaps = read_records(args.gaps) if args.gaps else []
    ideas = read_records(args.ideas) if args.ideas else []

    text = [
        "# Final Research Scout Report",
        "",
        "## 1. Research Scope and Assumptions",
        "_Fill in topic, venues, years, inclusion rules, and constraints._",
        "",
        "## 2. Search Strategy and Sources",
        "_Fill in source priority and search queries. Preserve provenance._",
        "",
        "## 3. Candidate Paper Pool",
        table(papers, ["paper_id", "title", "year", "venue", "paper_type", "screening_score", "category", "verification_status"]),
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
        "_List verified sources._",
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
