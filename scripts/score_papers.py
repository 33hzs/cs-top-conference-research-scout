#!/usr/bin/env python3
"""Score normalized papers with the default 100-point rubric.

Usage:
  python scripts/score_papers.py normalized_papers.json -o scored_papers.json

Sample input: JSON records produced by normalize_papers.py.
Sample output: same records plus screening_score, category, and status notes.
"""

from __future__ import annotations

import argparse
from common import clamp, num, read_records, safe_cli, write_records


WEIGHTS = {
    "topic_relevance": 25,
    "venue_quality": 15,
    "method_novelty": 15,
    "experimental_strength": 15,
    "reproducibility": 15,
    "idea_potential": 10,
    "impact_signal": 5,
}

VENUE_ALIASES = {
    "NEURAL INFORMATION PROCESSING SYSTEMS": "NEURIPS",
    "NIPS": "NEURIPS",
    "THE WEB CONFERENCE": "WWW",
    "WORLD WIDE WEB": "WWW",
    "ACM WWW": "WWW",
    "EMPIRICAL METHODS IN NATURAL LANGUAGE PROCESSING": "EMNLP",
    "NORTH AMERICAN CHAPTER OF THE ACL": "NAACL",
    "INTERNATIONAL CONFERENCE ON LEARNING REPRESENTATIONS": "ICLR",
    "INTERNATIONAL CONFERENCE ON MACHINE LEARNING": "ICML",
    "IEEE/CVF CONFERENCE ON COMPUTER VISION AND PATTERN RECOGNITION": "CVPR",
    "COMPUTER VISION AND PATTERN RECOGNITION": "CVPR",
    "INTERNATIONAL CONFERENCE ON COMPUTER VISION": "ICCV",
    "EUROPEAN CONFERENCE ON COMPUTER VISION": "ECCV",
    "MEDICAL IMAGE COMPUTING AND COMPUTER ASSISTED INTERVENTION": "MICCAI",
}
S_TIER = {"CVPR", "ICCV", "ECCV", "NEURIPS", "ICML", "ICLR", "ACL", "EMNLP", "SIGIR", "KDD", "WWW", "CHI", "SIGMOD", "VLDB", "ICSE", "MICCAI"}
A_TIER = {"AAAI", "IJCAI", "WACV", "NAACL", "COLING", "CIKM", "WSDM", "ICDM", "UBICOMP", "UIST", "FSE", "ASE", "OOPSLA", "ICDE"}


def canonical_venue(raw: str) -> str:
    text = str(raw or "").upper().replace("&", " AND ")
    for alias, canonical in VENUE_ALIASES.items():
        if alias in text:
            return canonical
    for venue in sorted(S_TIER | A_TIER, key=len, reverse=True):
        if venue in text.split() or text == venue:
            return venue
        if venue in text and any(marker in text for marker in [f"{venue} ", f" {venue}", f"{venue}-"]):
            return venue
    return text.strip()


def paper_type_group(raw: str) -> str:
    text = str(raw or "").lower()
    if "workshop" in text:
        return "workshop"
    if "findings" in text or "demo" in text:
        return "non-main"
    if "arxiv" in text or "preprint" in text:
        return "preprint"
    if "journal" in text:
        return "journal"
    if "survey" in text:
        return "survey"
    if "dataset" in text or "benchmark" in text:
        return "dataset/benchmark"
    if "system" in text or "tool" in text:
        return "system/tool"
    if "poster" in text or "oral" in text or "spotlight" in text or "main" in text or "conference" in text:
        return "main"
    return "unknown"


def venue_points(row: dict) -> float:
    venue = canonical_venue(row.get("venue", ""))
    ptype_group = paper_type_group(row.get("paper_type", ""))
    tier = str(row.get("venue_tier", "")).upper()
    if ptype_group == "preprint" and not row.get("official_url"):
        return 3
    if ptype_group in {"workshop", "non-main"}:
        return 7 if venue in S_TIER or tier == "S" else 6
    if ptype_group in {"journal", "survey", "dataset/benchmark", "system/tool"}:
        return 9 if venue in S_TIER or tier == "S" else 8
    if tier == "S" or venue in S_TIER:
        return 15
    if tier == "A" or venue in A_TIER:
        return 12
    return 8


def reproducibility_points(row: dict) -> float:
    text = " ".join(str(row.get(k, "")) for k in ["code_url", "code_availability", "data_availability", "notes"]).lower()
    score = 4
    if "github" in text or "code" in text and "available" in text:
        score += 6
    if "data" in text and "available" in text:
        score += 3
    if "implementation" in text or "config" in text:
        score += 2
    return clamp(score, 0, 15)


def category(score: float, row: dict) -> str:
    ptype = str(row.get("paper_type", "")).lower()
    if "excluded" in str(row.get("category", "")).lower():
        return "Excluded"
    if ("arxiv" in ptype or "preprint" in ptype or row.get("acceptance_verification_status") == "preprint_only") and not row.get("official_url"):
        return "Peripheral"
    if score >= 80:
        return "Core"
    if score >= 65:
        return "Strong Candidate"
    if score >= 50:
        return "Peripheral"
    return "Excluded"


def score(row: dict) -> dict:
    if not row.get("verification_status") and row.get("acceptance_verification_status"):
        row["verification_status"] = row["acceptance_verification_status"]
    relevance = clamp(num(row.get("relevance_score"), 60), 0, 100) / 100 * WEIGHTS["topic_relevance"]
    venue = venue_points(row)
    novelty = clamp(num(row.get("method_novelty"), 60), 0, 100) / 100 * WEIGHTS["method_novelty"]
    experiments = clamp(num(row.get("experimental_strength"), 60), 0, 100) / 100 * WEIGHTS["experimental_strength"]
    repro = reproducibility_points(row)
    idea = clamp(num(row.get("idea_potential"), 60), 0, 100) / 100 * WEIGHTS["idea_potential"]
    impact = clamp(num(row.get("impact_signal"), 40), 0, 100) / 100 * WEIGHTS["impact_signal"]
    total = round(relevance + venue + novelty + experiments + repro + idea + impact, 1)
    row["screening_score"] = total
    row["category"] = category(total, row)
    ptype = str(row.get("paper_type", "")).lower()
    if ("arxiv" in ptype or "preprint" in ptype or row.get("acceptance_verification_status") == "preprint_only") and not row.get("official_url"):
        row["verification_status"] = row.get("verification_status") or "unverified-preprint"
        note = "arXiv-only record cannot be treated as accepted without official verification."
        row["notes"] = f"{row.get('notes', '')} {note}".strip()
    if row.get("code_url") and not row.get("code_verification_status"):
        row["code_verification_status"] = "unverified"
    return row


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Score local paper records with the default 100-point screening rubric.",
        epilog="Example: python scripts/score_papers.py normalized_papers.json -o scored_papers.json",
    )
    parser.add_argument("input")
    parser.add_argument("-o", "--output", default="scored_papers.json")
    args = parser.parse_args()
    records = [score(row) for row in read_records(args.input)]
    write_records(records, args.output)
    print(f"Wrote {len(records)} scored papers to {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(safe_cli(main))
