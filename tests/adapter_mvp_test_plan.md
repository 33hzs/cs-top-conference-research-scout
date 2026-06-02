# Adapter MVP Test Plan

Default adapter validation must use mocked fixtures and require no live network.

Required checks:

- DBLP fixture extracts title, year, venue, DBLP URL, and returns `partially_verified`.
- ACL Anthology fixture extracts title, venue, year, paper type, URL, and distinguishes main vs Findings/demo in policy.
- OpenReview fixture verifies accepted/poster only when status is explicit.
- OpenReview ambiguous status must be marked `uncertain`.
- CVF fixture verifies CVPR/ICCV/ECCV main proceedings context only.
- arXiv fixture is always `preprint_only`.
- arXiv support cannot upgrade accepted venue status.
- Enrichment cannot override official verification.
- Cache hit/miss behavior is covered by CLI smoke tests.
- `--no-cache` avoids cache read/write.
- `--refresh` overwrites stale cache.
- Conflicting metadata should downgrade verification to uncertain or partially verified.
- No API keys are required.

Run:

```bash
python tests/run_adapter_fixture_tests.py
```
