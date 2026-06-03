# Validation Guide

Default validation is local and reproducible. It does not require live network access or API keys.

## Core Checks

```bash
python quick_validate.py
python tests/run_adapter_fixture_tests.py
python tests/run_record_validation_tests.py
```

Also run every helper script with `--help` before release packaging.

## Smoke Checks

The repository includes sanity-check artifacts:

- `tests/adapter_live_smoke/`: small adapter-assisted live smoke example. This is not exhaustive validation.
- `tests/adapter_workflow_integration/`: local adapter-to-workflow integration sanity check.
- `tests/report_generation_hardening/`: adapter-aware Markdown report rendering check.
- `tests/ppt_outline_hardening/`: adapter-aware Markdown PPT outline rendering check.

Fixture tests remain the default reproducible validation path. Live smoke results can become stale or fail because of source changes or network conditions; preserve uncertainty rather than fabricating missing fields.

## What Validation Does Not Prove

Passing validation does not prove publication-grade correctness, complete coverage, full-PDF understanding, code reproducibility, or academic novelty. Human verification against official sources is still required before academic use.

