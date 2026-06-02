# Adapter-To-Workflow Integration Smoke Test

This folder contains a small local integration sanity check for the v0.3.0-pre adapter MVP. It verifies that adapter-assisted records can flow into the existing v0.2-style workflow scripts without breaking paper scoring or report generation.

This is not a full research demo, not exhaustive adapter validation, and not publication-grade verification. Fixture tests remain the default reproducible test path.

## Pipeline

1. `scripts/verify_papers.py` verifies known records with source-specific adapters.
2. `scripts/enrich_papers.py` preserves source metadata and provenance.
3. `scripts/score_papers.py` scores the adapter-enriched records.
4. `scripts/export_markdown_report.py` generates a small Markdown report shell.

## Behavior Checks

- ARES verifies through ACL Anthology metadata.
- An ACL Findings paper remains `partially_verified` and `findings`, not main conference.
- Self-RAG verifies through OpenReview only because explicit oral status is present.
- M3T verifies through a clear CVF CVPR main-proceedings page.
- BEIR remains DBLP metadata-only / `partially_verified`; acceptance status is still uncertain.
- The arXiv-only survey remains `preprint_only` and is not upgraded to accepted.
- Provenance and uncertain fields survive verify, enrich, and scoring.
- Preprint-only and metadata-only records are not ranked as `Core`.
