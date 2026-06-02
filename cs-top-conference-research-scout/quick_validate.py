#!/usr/bin/env python3
"""Quick repository validation for cs-top-conference-research-scout.

This script checks release-critical files and controlled demo structure. It does
not run literature searches, inspect private data, call APIs, or modify files.

Usage:
    python quick_validate.py
"""

from __future__ import annotations

from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parent


REQUIRED_FILES = [
    "SKILL.md",
    "README.md",
    "LICENSE",
    "SECURITY.md",
    "CONTRIBUTING.md",
    "CHANGELOG.md",
    "RELEASE_CHECKLIST.md",
    "VERSION",
    ".gitignore",
    "examples/demo_outputs/README.md",
    "examples/demo_outputs/medical_image_classification_demo/README.md",
    "examples/demo_outputs/medical_image_classification_demo/medical_image_classification_demo_report.md",
    "examples/demo_outputs/medical_image_classification_demo/medical_image_classification_candidate_papers.md",
    "examples/demo_outputs/medical_image_classification_demo/medical_image_classification_gap_evidence_matrix.md",
    "examples/demo_outputs/medical_image_classification_demo/medical_image_classification_ideas.md",
    "examples/demo_outputs/medical_image_classification_demo/medical_image_classification_demo_audit.md",
    "examples/demo_outputs/rag_reliability_demo/README.md",
    "examples/demo_outputs/rag_reliability_demo/rag_reliability_demo_report.md",
    "examples/demo_outputs/rag_reliability_demo/rag_reliability_candidate_papers.md",
    "examples/demo_outputs/rag_reliability_demo/rag_reliability_gap_evidence_matrix.md",
    "examples/demo_outputs/rag_reliability_demo/rag_reliability_ideas.md",
    "examples/demo_outputs/rag_reliability_demo/rag_reliability_demo_audit.md",
]


REQUIRED_TEXT = {
    "VERSION": ["0.2.0-pre"],
    "README.md": [
        "v0.2.0 Pre-Release Status",
        "not a live search engine",
        "not a publication-ready literature review generator",
        "No live API adapters",
    ],
    "examples/demo_outputs/README.md": [
        "not publication-ready",
        "Medical image classification",
        "RAG reliability",
    ],
    "examples/demo_outputs/medical_image_classification_demo/README.md": [
        "controlled demo",
        "not a publication-ready literature review",
        "7 direct/low-label core papers",
        "No PPTX was generated",
    ],
    "examples/demo_outputs/rag_reliability_demo/README.md": [
        "controlled demo",
        "not a publication-ready literature review",
        "13 direct-core papers",
        "No PPTX was generated",
    ],
    "examples/demo_outputs/rag_reliability_demo/rag_reliability_demo_report.md": [
        "13, including 2 NeurIPS Datasets and Benchmarks benchmark/core anchors",
        "program-verified",
        "CRAG",
        "ClashEval",
    ],
    "examples/demo_outputs/medical_image_classification_demo/medical_image_classification_demo_report.md": [
        "7 direct or low-label core papers",
        "not publication-ready",
    ],
}


def fail(message: str) -> None:
    print(f"FAIL: {message}")


def main() -> int:
    failures: list[str] = []

    for rel_path in REQUIRED_FILES:
        path = ROOT / rel_path
        if not path.is_file():
            failures.append(f"Missing required file: {rel_path}")

    for rel_path, snippets in REQUIRED_TEXT.items():
        path = ROOT / rel_path
        if not path.is_file():
            continue
        text = path.read_text(encoding="utf-8")
        for snippet in snippets:
            if snippet not in text:
                failures.append(f"Missing expected text in {rel_path}: {snippet}")

    if failures:
        for item in failures:
            fail(item)
        return 1

    print("PASS: quick repository validation completed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
