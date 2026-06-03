# Provenance Schema

Every adapter-produced paper record should preserve the source evidence used to create or verify it.

## ProvenanceEntry

```json
{
  "source_name": "acl",
  "source_url": "https://aclanthology.org/2024.naacl-long.20/",
  "retrieved_at": "2026-06-02T00:00:00Z",
  "source_trust_level": "official_proceedings",
  "fields_verified": ["title", "year", "venue", "paper_type"],
  "fields_uncertain": ["code"],
  "notes": "ACL Anthology verifies ACL-family venue and paper type."
}
```

## PaperRecord

```json
{
  "paper_id": "P01",
  "title": "Example Paper",
  "authors": ["Ada Example"],
  "year": "2024",
  "venue": "NAACL",
  "paper_type": "main conference",
  "acceptance_verification_status": "verified",
  "official_url": "https://aclanthology.org/2024.naacl-long.20/",
  "dblp_url": "",
  "acl_url": "https://aclanthology.org/2024.naacl-long.20/",
  "openreview_url": "",
  "cvf_url": "",
  "arxiv_url": "",
  "source_records": [],
  "verified_fields": ["title", "year", "venue", "paper_type"],
  "uncertain_fields": ["code"],
  "notes": ""
}
```

## Verification Status

- `verified`: official or trusted source explicitly verifies the relevant status.
- `partially_verified`: metadata is verified but acceptance context or paper type remains incomplete.
- `uncertain`: evidence is incomplete or ambiguous.
- `rejected`: trusted source indicates withdrawn or rejected status.
- `preprint_only`: arXiv preprint support only.

## Non-Override Rule

Enrichment sources must not override official verification. arXiv must never upgrade a paper to accepted status.

## Local Validation

Use `scripts/validate_records.py` to check adapter and workflow outputs for provenance drift. The validator is local, dependency-free, and designed to allow partial or uncertain records when they are labeled.

Validation checks include:

- required paper fields such as title, year, venue, paper type, and acceptance verification status;
- required provenance fields such as source name, source URL, retrieval time, trust level, verified fields, uncertain fields, and notes;
- arXiv-only records staying `preprint_only`;
- DBLP metadata-only records not becoming full acceptance proof;
- Findings, demo, workshop, and preprint records remaining distinguishable from main conference papers.

Passing validation does not prove publication-grade correctness. Human verification against official sources is still required before academic use.
