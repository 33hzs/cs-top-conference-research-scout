#!/usr/bin/env python3
"""Build a Markdown PPT outline from ranked ideas, papers, and gaps.

Usage:
  python scripts/build_ppt_outline.py ranked_ideas.json -o slides_outline.md
  python scripts/build_ppt_outline.py --papers scored_papers.json --gaps scored_gaps.json --ideas ranked_ideas.json -o slides_outline.md

Sample input: ranked idea records from score_ideas.py, optionally with scored papers
and scored gaps.
Sample output: Markdown slide outline with cluster/gap/idea-driven structure.
"""

from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any
from common import read_records, safe_cli


def val(row: dict, *keys: str, default: str = "") -> str:
    for key in keys:
        if row.get(key) not in (None, ""):
            return str(row.get(key))
    return default


def top_papers(papers: list[dict], limit: int = 5) -> list[dict]:
    return sorted(papers, key=lambda r: float(r.get("screening_score") or 0), reverse=True)[:limit]


def summarize_clusters(papers: list[dict]) -> str:
    if not papers:
        return "Use the paper cluster matrix once scored papers are available."
    clusters: dict[tuple[str, str], list[str]] = defaultdict(list)
    for paper in papers:
        key = (val(paper, "task", "Task", default="unspecified task"), val(paper, "method_family", "Method family", default="unspecified method"))
        clusters[key].append(val(paper, "paper_id", "Paper ID", default="?"))
    parts = []
    for (task, method), ids in list(clusters.items())[:4]:
        parts.append(f"{task} / {method}: {', '.join(ids[:5])}")
    return "; ".join(parts)


def summarize_candidate_ranking(papers: list[dict]) -> str:
    if not papers:
        return "Show candidate ranking after paper scoring."
    items = []
    for paper in top_papers(papers, 5):
        items.append(f"{val(paper, 'paper_id', 'Paper ID', default='?')} {val(paper, 'title', 'Title', default='untitled')} ({val(paper, 'screening_score', 'Screening score', default='?')})")
    return "; ".join(items)


def summarize_code_availability(papers: list[dict]) -> str:
    if not papers:
        return "Add code availability and verification status after candidate screening."
    statuses = Counter((val(p, "code_verification_status", "Code verification status", default="unknown") or "unknown").lower() for p in papers)
    available = sum(1 for p in papers if val(p, "code_url", "Code URL"))
    return f"{available}/{len(papers)} papers list code URLs; verification status counts: " + ", ".join(f"{k}={v}" for k, v in sorted(statuses.items()))


def summarize_gaps(gaps: list[dict]) -> str:
    if not gaps:
        return "Use Gap Evidence Matrix after scored gaps are available."
    backed = [g for g in gaps if str(g.get("evidence_backed", "")).lower() == "true" or g.get("evidence_backed") is True]
    pool = backed or gaps
    items = []
    for gap in pool[:4]:
        items.append(f"{val(gap, 'gap_id', 'Gap ID', default='?')}: {val(gap, 'gap_title', 'Gap title', default='untitled gap')} (support={val(gap, 'support_count', default='?')}, score={val(gap, 'gap_priority_score', default='?')})")
    if not backed:
        items.append("No gaps have 2+ supporting papers yet; treat as low-evidence.")
    return "; ".join(items)


def build(ideas: list[dict], papers: list[dict] | None = None, gaps: list[dict] | None = None) -> str:
    papers = papers or []
    gaps = gaps or []
    top = ideas[:3]
    lines = ["# Research Scout PPT Outline", "", "| Slide | Action title | Exhibit | Speaker notes |", "|---:|---|---|---|"]
    base = [
        ("1", "This project scouts a focused CS research direction", "Title slide", "State topic, scope, and meeting goal."),
        ("2", "The strongest opportunity is selected from verified literature gaps", "Executive summary", "Name top recommendation and evidence basis."),
        ("3", "The topic matters because current systems still leave measurable gaps", "Motivation", "Connect task importance to datasets, users, or deployment."),
        ("4", "The search prioritizes official top-conference sources over secondary claims", "Source strategy table", "Mention arXiv is supplementary unless accepted venue is verified."),
        ("5", "The literature clusters by task, method, dataset, and limitation type", "Taxonomy matrix", "Explain clusters rather than one paper at a time."),
        ("6", "Core paper clusters reveal recurring technical and evaluation patterns", "Cluster matrix", summarize_clusters(papers)),
        ("7", "Representative papers define the current frontier", "Top paper table", summarize_candidate_ranking(papers)),
        ("8", "Code and data availability shape feasible research directions", "Candidate ranking and code table", summarize_code_availability(papers)),
        ("9", "Evidence-backed gaps narrow the idea space", "Gap Evidence Matrix", summarize_gaps(gaps)),
    ]
    for row in base:
        lines.append("| " + " | ".join(row) + " |")
    for i, idea in enumerate(top, 10):
        title = idea.get("title") or idea.get("Idea title") or f"Research idea {i-9}"
        score = idea.get("overall_score", "")
        lines.append(f"| {i} | Idea {i-9}: {title} is testable with a minimum viable experiment | Idea card | Score: {score}. Explain hypothesis, baselines, metrics, risk, and kill criteria. |")
    lines += [
        "| 13 | Comparing ideas shows the recommended path has the best evidence-feasibility tradeoff | Idea ranking table | Explain why weaker ideas are deferred. |",
        "| 14 | The first experiment should validate the core hypothesis before scaling | MVE timeline | Define 1-week, 1-month, and 3-month plan. |",
        "| 15 | The next step is a small reproducible experiment with explicit kill criteria | Risks and references | End with next actions and citations. |",
        "",
        "## Backup Slides",
        "",
        "- Core paper cards",
        "- Full candidate paper table",
        "- Detailed gap evidence",
        "- Dataset and benchmark summary",
        "- Code availability table",
        "- Extended references",
    ]
    return "\n".join(lines) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Build a simple academic Markdown PPT outline from ranked ideas.",
        epilog="Examples: python scripts/build_ppt_outline.py ranked_ideas.json -o slides_outline.md; python scripts/build_ppt_outline.py --papers scored_papers.json --gaps scored_gaps.json --ideas ranked_ideas.json -o slides_outline.md",
    )
    parser.add_argument("input", nargs="?", help="Backward-compatible positional ranked ideas input.")
    parser.add_argument("--papers", help="Optional scored papers JSON/CSV/Markdown input.")
    parser.add_argument("--gaps", help="Optional scored gaps JSON/CSV/Markdown input.")
    parser.add_argument("--ideas", help="Ranked ideas JSON/CSV/Markdown input.")
    parser.add_argument("-o", "--output", default="slides_outline.md")
    args = parser.parse_args()
    ideas_path = args.ideas or args.input
    if not ideas_path:
        raise ValueError("Provide ranked ideas as positional input or with --ideas")
    ideas = read_records(ideas_path)
    papers = read_records(args.papers) if args.papers else []
    gaps = read_records(args.gaps) if args.gaps else []
    text = build(ideas, papers=papers, gaps=gaps)
    Path(args.output).write_text(text, encoding="utf-8")
    print(f"Wrote PPT outline to {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(safe_cli(main))
