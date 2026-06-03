# Record Validation Test Plan

These tests cover the local schema/provenance validator added for Stage B.

The validator is dependency-free and does not use live network access. It checks
whether adapter-assisted records preserve provenance, uncertainty, paper type,
and acceptance status as they move through verify, enrich, score, and report
workflows.

## Required Behaviors

- Valid partial DBLP metadata records pass with no error and are not treated as full acceptance proof.
- arXiv-only records remain `preprint_only`.
- Missing provenance produces a warning in default mode.
- Missing provenance produces a failure in `--strict` mode.
- ACL Findings/demo records remain non-main and should not be silently treated as main conference.
- Scored records preserve `acceptance_verification_status`, `paper_type`, `venue`, `source_records`, and `uncertain_fields`.
- `--allow-partial` permits uncertain but properly labeled records in strict workflows.

## Default Test Command

```bash
python tests/run_record_validation_tests.py
```

## Manual Smoke Commands

```bash
python scripts/validate_records.py tests/adapter_live_smoke/adapter_live_smoke_records.json
python scripts/validate_records.py tests/adapter_workflow_integration/adapter_workflow_verified.json
python scripts/validate_records.py tests/adapter_workflow_integration/adapter_workflow_enriched.json
python scripts/validate_records.py tests/adapter_workflow_integration/adapter_workflow_scored_papers.json
```

## Non-Goals

- The validator does not prove paper acceptance beyond the provided provenance.
- The validator does not inspect PDFs or code repositories.
- The validator does not make generated research outputs publication-ready.
