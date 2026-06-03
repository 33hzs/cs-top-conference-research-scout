# Record Validation Smoke Test

Run these commands locally after adapter workflow changes:

```bash
python scripts/validate_records.py tests/adapter_live_smoke/adapter_live_smoke_records.json
python scripts/validate_records.py tests/adapter_workflow_integration/adapter_workflow_verified.json
python scripts/validate_records.py tests/adapter_workflow_integration/adapter_workflow_enriched.json
python scripts/validate_records.py tests/adapter_workflow_integration/adapter_workflow_scored_papers.json
python scripts/validate_records.py tests/adapter_workflow_integration/adapter_workflow_scored_papers.json --strict --format json
```

Expected result:

- The checked-in adapter smoke records pass.
- Partial DBLP metadata remains `partially_verified`.
- arXiv-only records remain `preprint_only`.
- Provenance entries include source name, URL, retrieval time, trust level, verified fields, uncertain fields, and notes.
- Strict mode fails on records with critical missing provenance.

This is a local schema/provenance check only. It does not prove publication-grade correctness and does not replace human verification against official sources.
