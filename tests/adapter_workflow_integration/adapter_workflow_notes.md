# Adapter Workflow Integration Notes

Result: passed as a local sanity check.

The integration test intentionally uses a tiny known-paper set from ACL Anthology, OpenReview, CVF, DBLP, and arXiv. It demonstrates adapter-to-workflow compatibility only; it does not measure coverage, search recall, full-paper reading quality, code reproducibility, or publication readiness.

## Compatibility Fixes Applied

- `verify_papers.py` now carries normalized `authors`, `year`, `venue`, and `paper_type` into verified workflow rows when the input row lacks them.
- `enrich_papers.py` now carries normalized `venue` and `paper_type` into enriched rows when missing.
- `score_papers.py` treats ACL Findings/demo records as non-main paper types for venue scoring.
- `score_papers.py` treats `preprint` / `preprint_only` records as peripheral unless independently verified by an official source.
- `sources.dblp` direct lookup now tries the DBLP mirror XML endpoint if the primary XML endpoint is unavailable.

## Smoke Assertions

- arXiv-only remains `preprint_only`.
- DBLP metadata remains `partially_verified`, not accepted conference proof.
- OpenReview acceptance is used only when explicit status exists.
- ACL Findings remains non-main.
- CVF main proceedings context is preserved.
- Provenance and uncertainty fields survive through scoring.
