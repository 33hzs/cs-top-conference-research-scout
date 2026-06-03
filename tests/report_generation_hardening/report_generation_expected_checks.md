# Report Generation Expected Checks

The generated `report_generation_output.md` should include:

- `acceptance_verification_status`
- `Source And Verification Summary`
- `provenance_summary`
- `preprint-only; not accepted without independent verification`
- `metadata/partial verification; acceptance remains cautious`
- `non-main paper type; do not treat as main-conference evidence`
- `uncertain verification`
- `Uncertain fields`
- `source_links`
- `code_verification_status`
- `not prove publication-grade correctness`

The generated report should not dump raw JSON `source_records` unless `--verbose-provenance` is used.
