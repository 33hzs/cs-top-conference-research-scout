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


def paper_type_group(row: dict) -> str:
    text = val(row, "paper_type", "Paper type", default="uncertain").lower()
    if "findings" in text:
        return "findings"
    if "demo" in text:
        return "demo"
    if "workshop" in text:
        return "workshop"
    if "preprint" in text or "arxiv" in text:
        return "preprint"
    if "metadata" in text:
        return "metadata-only"
    if "benchmark" in text or "dataset" in text:
        return "benchmark/dataset"
    if "system" in text or "tool" in text:
        return "system/tool"
    if "main" in text or "conference" in text:
        return "main"
    return "uncertain"


def caution_label(row: dict) -> str:
    status = val(row, "acceptance_verification_status", "verification_status", default="").lower()
    ptype = paper_type_group(row)
    if status == "preprint_only" or ptype == "preprint":
        return "preprint-only"
    if status == "partially_verified" and ptype in {"metadata-only", "benchmark/dataset", "uncertain"}:
        return "metadata/partial"
    if ptype in {"findings", "demo", "workshop"}:
        return f"non-main {ptype}"
    if status in {"uncertain", "unverified", ""}:
        return "uncertain"
    return ""


def provenance_sources(row: dict) -> str:
    entries = row.get("source_records") or row.get("provenance") or []
    if not isinstance(entries, list):
        return "no provenance"
    parts = []
    for entry in entries:
        if not isinstance(entry, dict):
            continue
        source = val(entry, "source_name", default="?")
        trust = val(entry, "source_trust_level", default="")
        label = f"{source}/{trust}" if trust else source
        if label not in parts:
            parts.append(label)
    return ", ".join(parts[:3]) if parts else "no provenance"


def summarize_evidence_hygiene(papers: list[dict]) -> str:
    if not papers:
        return "No paper records supplied yet; add verified candidate table before presenting evidence claims."
    statuses = Counter(val(p, "acceptance_verification_status", "verification_status", default="uncertain") or "uncertain" for p in papers)
    types = Counter(paper_type_group(p) for p in papers)
    provenance_missing = sum(1 for p in papers if not (p.get("source_records") or p.get("provenance")))
    status_text = ", ".join(f"{k}={v}" for k, v in sorted(statuses.items()))
    type_text = ", ".join(f"{k}={v}" for k, v in sorted(types.items()))
    missing = f"; missing provenance={provenance_missing}" if provenance_missing else ""
    return f"Verification: {status_text}. Paper types: {type_text}{missing}. Treat preprints, metadata-only, Findings/demo/workshop, and uncertain records cautiously."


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
        caution = caution_label(paper)
        suffix = f", {caution}" if caution else ""
        items.append(f"{val(paper, 'paper_id', 'Paper ID', default='?')} {val(paper, 'title', 'Title', default='untitled')} ({val(paper, 'screening_score', 'Screening score', default='?')}; {val(paper, 'acceptance_verification_status', 'verification_status', default='uncertain')}{suffix})")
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


def summarize_ideas(ideas: list[dict]) -> list[dict]:
    placeholders = [
        {"title": "Placeholder idea 1: derive from strongest evidence-backed gap", "overall_score": "TBD"},
        {"title": "Placeholder idea 2: compare against feasible baselines", "overall_score": "TBD"},
        {"title": "Placeholder idea 3: define only after gap evidence is verified", "overall_score": "TBD"},
    ]
    output = list(ideas[:3])
    while len(output) < 3:
        output.append(placeholders[len(output)])
    return output


def backup_paper_cards(papers: list[dict]) -> list[str]:
    lines = []
    for paper in top_papers(papers, 8):
        pid = val(paper, "paper_id", "Paper ID", default="?")
        title = val(paper, "title", "Title", default="untitled")
        status = val(paper, "acceptance_verification_status", "verification_status", default="uncertain")
        ptype = val(paper, "paper_type", "Paper type", default="uncertain")
        caution = caution_label(paper) or "none"
        sources = provenance_sources(paper)
        lines.append(f"- {pid}: {title}; status={status}; type={ptype}; caution={caution}; sources={sources}")
    return lines


def build(ideas: list[dict], papers: list[dict] | None = None, gaps: list[dict] | None = None, include_evidence_hygiene: bool = True) -> str:
    papers = papers or []
    gaps = gaps or []
    top = summarize_ideas(ideas)
    lines = ["# Research Scout PPT Outline", "", "| Slide | Action title | Exhibit | Speaker notes |", "|---:|---|---|---|"]
    base = [
        ("1", "This project scouts a focused CS research direction", "Title slide", "State topic, scope, and meeting goal."),
        ("2", "The strongest opportunity is selected from verified literature gaps", "Executive summary", "Name top recommendation and evidence basis."),
        ("3", "The topic matters because current systems still leave measurable gaps", "Motivation", "Connect task importance to datasets, users, or deployment."),
        ("4", "The search prioritizes official top-conference sources over secondary claims", "Source strategy and evidence hygiene table", summarize_evidence_hygiene(papers) if include_evidence_hygiene else "Mention arXiv is supplementary unless accepted venue is verified."),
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
        "| 15 | The next step is a small reproducible experiment with explicit kill criteria | Risks, evidence cautions, and references | End with next actions, citations, and remaining verification work. |",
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
    if papers:
        lines += ["", "## Backup Paper Card Suggestions", ""]
        lines.extend(backup_paper_cards(papers))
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
    parser.add_argument("--include-evidence-hygiene-slide", action="store_true", help="Force evidence hygiene summary even when paper records are sparse.")
    parser.add_argument("-o", "--output", default="slides_outline.md")
    args = parser.parse_args()
    ideas_path = args.ideas or args.input
    if not ideas_path and not args.papers:
        raise ValueError("Provide ranked ideas as positional input/--ideas or provide --papers for a paper-driven outline")
    ideas = read_records(ideas_path) if ideas_path else []
    papers = read_records(args.papers) if args.papers else []
    gaps = read_records(args.gaps) if args.gaps else []
    text = build(ideas, papers=papers, gaps=gaps, include_evidence_hygiene=bool(papers) or args.include_evidence_hygiene_slide)
    Path(args.output).write_text(text, encoding="utf-8")
    print(f"Wrote PPT outline to {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(safe_cli(main))
