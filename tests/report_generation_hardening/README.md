# Report Generation Hardening Smoke Test

This folder contains a local smoke test for adapter-aware Markdown report generation.

The fixture is synthetic and intentionally small. It checks rendering behavior, not literature coverage or publication-grade correctness.

## Files

- `report_generation_input.json`: synthetic adapter-enriched/scored paper records.
- `report_generation_output.md`: generated Markdown report.
- `report_generation_expected_checks.md`: human-readable checks for the generated report.

## Command

```bash
python scripts/export_markdown_report.py --papers tests/report_generation_hardening/report_generation_input.json -o tests/report_generation_hardening/report_generation_output.md
```

Optional detailed provenance:

```bash
python scripts/export_markdown_report.py --papers tests/report_generation_hardening/report_generation_input.json --verbose-provenance -o tests/report_generation_hardening/report_generation_output.md
```

## Expected Behavior

- arXiv/preprint-only records are visibly cautious.
- DBLP metadata-only records are visibly partial, not full acceptance proof.
- ACL Findings records are not treated as main-conference evidence.
- Uncertain fields are displayed.
- Source records are summarized by default, not dumped in full.
- The report states that provenance summaries are not publication-grade correctness.
