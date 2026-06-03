# Local Completion Roadmap

This roadmap replaces the earlier plan to publish `v0.3.0-pre` separately. Continue development locally until `cs-top-conference-research-scout` is complete, fully tested, documented, and ready for one final GitHub release.

Do not push, create a GitHub release, create or move public tags, modify `examples/demo_outputs/`, generate PPTX, or add risky broad features without a separate plan.

## Current Local Baseline

- `v0.2.0-pre` is already published on GitHub.
- Local adapter MVP work is complete for DBLP, ACL Anthology, OpenReview, CVF, and arXiv.
- Fixture tests passed.
- Adapter-assisted live smoke sanity check passed.
- Adapter-to-workflow integration smoke test passed.
- Local release-candidate audit passed.
- Local `master` is ahead of `origin/master` by unpublished commits.
- Existing `v0.3.0-pre` tag remains on an older local pre-smoke commit and should not be moved until a final release decision is made.

## Recommended Final Release Target

Recommended target: `v0.5.0`.

Tradeoff:

- `v0.4.0` would be appropriate for a modest adapter-hardening release, but the goal now is a single final public release after multiple local stabilization stages. A `v0.4.0` label may undersell the amount of validation and workflow hardening planned.
- `v0.5.0` signals a substantially more mature pre-1.0 skill: adapter MVP, schema validation, workflow integration, report generation hardening, documentation, examples, and release packaging. It avoids overclaiming production/publication-grade readiness.
- `v1.0.0` should wait until the project has sustained use across more domains, stronger automated schema tests, clearer API stability, and possibly CI. The skill should not imply publication-grade automation or complete literature coverage.

Final release language should say: `v0.5.0` is a mature controlled workflow release, not a live search engine and not a publication-ready literature review generator.

## Definition Of Done

Required features:

- Stable `SKILL.md` workflow for CS top-conference research scouting.
- Venue/tier defaults and source-priority policies remain clear and overrideable.
- Optional no-key adapters for DBLP, ACL Anthology, OpenReview, CVF, and arXiv.
- Adapter outputs preserve provenance, uncertainty, and acceptance-status boundaries.
- arXiv-only records remain `preprint_only`.
- DBLP remains metadata/partial verification unless official proceedings evidence is separately available.
- ACL Findings/demo records remain non-main.
- OpenReview acceptance is used only when explicit.
- CVF main proceedings verification does not treat workshop pages as main conference.
- Adapter-assisted records flow into scoring, report generation, and PPT outline generation without dropping provenance.
- Helper scripts remain safe, dependency-light, and non-destructive.

Optional features before final release:

- More mocked adapter fixtures for edge cases.
- CLI validation command for provenance/schema checks.
- Markdown report polish for adapter-assisted records.
- PPT outline hardening using adapter-enriched paper tables.
- Additional README examples showing safe adapter use.

Explicitly deferred features:

- Full-PDF reading.
- Code repository reproducibility inspection.
- Default PPTX generation.
- Heavy crawling or broad autonomous source harvesting.
- Citation-count-first ranking.
- Any paid API dependency.
- Semantic Scholar and OpenAlex adapters unless separately planned as enrichment-only and non-acceptance-verifying.
- Zotero/BibTeX export.

Quality requirements:

- No fabricated papers, venues, URLs, repositories, datasets, metrics, or results.
- Weak/uncertain evidence must stay visibly labeled.
- Preprints, workshops, Findings, demos, benchmark papers, metadata-only records, and main conference papers must remain distinguishable.
- Local scripts must fail softly and preserve input records on adapter/network failure.
- No secrets, caches, local bytecode, PPTX files, or temporary outputs committed.

Documentation requirements:

- README describes final version status without v1.0 claims.
- CHANGELOG has a final release section.
- RELEASE_CHECKLIST matches the final target version.
- Adapter policy and provenance schema match implementation.
- Smoke tests are described as sanity checks, not exhaustive validation.
- Demo READMEs continue to state that demo outputs are not publication-ready.
- `examples/demo_outputs/` remains unchanged unless explicitly revised.

Test requirements:

- `python quick_validate.py` passes.
- `python tests/run_adapter_fixture_tests.py` passes.
- All helper script `--help` commands pass.
- v0.2-style script smoke chain passes.
- Adapter-to-workflow integration artifact assertions pass.
- If live tests are rerun, failures are recorded as uncertainty rather than patched over with fabricated data.
- `git diff -- examples/demo_outputs` is empty unless an explicit demo task changed it.

Release requirements:

- Working tree clean.
- No private files, caches, secrets, generated PPTX, or temporary files staged.
- Final release notes drafted.
- Final tag strategy decided once, at release time.
- GitHub push/release only after explicit instruction.

## Stage A: Adapter Hardening

Goal:

Harden existing adapters without adding new sources. Improve edge-case handling for source lookup, malformed responses, ambiguous matches, and status downgrades.

Files likely to change:

- `sources/dblp.py`
- `sources/acl_anthology.py`
- `sources/openreview_adapter.py`
- `sources/cvf.py`
- `sources/arxiv_adapter.py`
- `sources/base.py`
- `sources/errors.py`
- `tests/fixtures/`
- `tests/run_adapter_fixture_tests.py`
- `tests/adapter_mvp_test_plan.md`

Tests to run:

- `python tests/run_adapter_fixture_tests.py`
- New fixture assertions for every adapter edge case touched.
- Adapter CLI `--help` commands.
- `python quick_validate.py`

Risks:

- Overfitting parsers to current HTML.
- Accidentally upgrading uncertain records to verified.
- Adding live-network assumptions to default tests.

Acceptance criteria:

- All adapter fixture tests pass without network.
- arXiv cannot verify accepted status.
- DBLP remains metadata/partial verification.
- OpenReview ambiguous submissions remain uncertain.
- ACL Findings/demo remain non-main.
- CVF workshop pages remain uncertain.

Commit locally:

Yes. Use a small focused commit such as `Harden source adapters with fixture coverage`.

## Stage B: Schema And Provenance Validation

Goal:

Add explicit local validation for `PaperRecord`, `SourceRecord`, `ProvenanceEntry`, and scored/enriched JSON outputs.

Files likely to change:

- `sources/records.py`
- `references/provenance_schema.md`
- `quick_validate.py`
- New `tests/validate_records.py` or `scripts/validate_records.py`
- `tests/adapter_workflow_integration/`

Tests to run:

- Schema validator on fixture outputs.
- Schema validator on adapter live smoke records.
- Schema validator on adapter workflow integration records.
- `python quick_validate.py`
- `python tests/run_adapter_fixture_tests.py`

Risks:

- Creating a schema too rigid for user-supplied paper tables.
- Blocking useful partial records instead of warning.

Acceptance criteria:

- Required provenance fields are checked.
- Missing critical provenance creates warnings or validation failure in tests.
- Partial/uncertain records remain allowed if properly labeled.
- Existing v0.2-style scripts still accept simple JSON/CSV/Markdown inputs.

Commit locally:

Yes. Use a focused commit such as `Add provenance schema validation`.

## Stage C: Report Generation Workflow Hardening

Goal:

Make report generation handle adapter-enriched records cleanly, including acceptance status, provenance notes, uncertainty fields, code verification cautions, and source links.

Files likely to change:

- `scripts/export_markdown_report.py`
- `templates/final_report_template.md`
- `templates/candidate_paper_table.md`
- `tests/adapter_workflow_integration/adapter_workflow_report.md`
- `tests/adapter_workflow_integration/README.md`

Tests to run:

- Adapter-to-workflow integration smoke chain.
- v0.2-style script smoke chain.
- `python quick_validate.py`
- Report output inspection for `preprint_only`, `partially_verified`, `uncertain_fields`, and `source_records`.

Risks:

- Overcomplicating report output.
- Turning a structured report into a noisy provenance dump.

Acceptance criteria:

- Report shows `acceptance_verification_status`.
- Report includes source/provenance summary without excessive raw data.
- arXiv-only and DBLP metadata-only records are visibly cautious.
- Existing report generation still works with non-adapter inputs.

Commit locally:

Yes. Use a focused commit such as `Harden adapter-aware report generation`.

## Stage D: PPT Outline Workflow Hardening

Goal:

Ensure PPT outline generation can use adapter-enriched scored papers while staying cluster/gap/idea-driven and not generating PPTX by default.

Files likely to change:

- `scripts/build_ppt_outline.py`
- `references/ppt_structure_template.md`
- `templates/slides_outline.md`
- `tests/adapter_workflow_integration/`

Tests to run:

- Build outline from adapter workflow scored papers.
- Existing v0.2-style PPT outline smoke chain.
- `python quick_validate.py`
- All helper script `--help` commands.

Risks:

- Accidentally drifting into PPTX generation.
- Producing paper-by-paper decks by default.

Acceptance criteria:

- Outline remains supervisor-meeting friendly.
- Main slides are cluster/gap/idea-driven.
- Paper cards remain backup material.
- Speaker-note fields remain available.
- No PPTX is generated.

Commit locally:

Yes. Use a focused commit such as `Harden adapter-aware PPT outline generation`.

## Stage E: Documentation And Examples

Goal:

Prepare final public-facing documentation without claiming publication-grade automation.

Files likely to change:

- `README.md`
- `CHANGELOG.md`
- `RELEASE_CHECKLIST.md`
- `scripts/README.md`
- `references/live_source_adapter_policy.md`
- `references/provenance_schema.md`
- `tests/adapter_cli_smoke_test.md`
- New final release notes draft.

Tests to run:

- `python quick_validate.py`
- Documentation grep for stale version/status language.
- `git diff -- examples/demo_outputs`

Risks:

- Stale `v0.3.0-pre` language.
- Overstating live adapter reliability.
- Making demos appear publication-ready.

Acceptance criteria:

- Final target version language is consistent.
- README clearly says controlled workflow, optional adapters, no publication-grade guarantee.
- Deferred features are explicit.
- Smoke tests are described as sanity checks.
- Demo caveats remain visible.

Commit locally:

Yes. Use a focused commit such as `Prepare final release documentation`.

## Stage F: Final Validation And Release Packaging

Goal:

Produce the final release-ready local state. Do not push or release until explicitly instructed.

Files likely to change:

- `VERSION`
- `CHANGELOG.md`
- `RELEASE_CHECKLIST.md`
- Release notes draft, for example `RELEASE_NOTES_v0.5.0.md`
- Possibly `quick_validate.py`

Tests to run:

- `python quick_validate.py`
- `python tests/run_adapter_fixture_tests.py`
- All helper script `--help` commands.
- v0.2-style script smoke chain.
- Adapter-to-workflow integration artifact assertions.
- Optional live adapter smoke rerun only if explicitly requested.
- `git diff -- examples/demo_outputs`
- Search for caches/secrets/temp files.

Risks:

- Moving tags too early.
- Accidentally staging local caches or live outputs.
- Publishing before final release notes are reviewed.

Acceptance criteria:

- Working tree clean after commit.
- Release notes complete.
- No examples/demo output drift.
- No private or generated binary artifacts.
- Clear manual commands for final push/tag/release, but not executed.

Commit locally:

Yes. Use a final local commit such as `Prepare final v0.5.0 release package`.

## Recommended Next Implementation Sprint

Next sprint: Stage B, schema and provenance validation.

Why this should come next:

- Adapter behavior is already functional enough to feed the workflow.
- The main remaining reliability risk is silent schema drift: provenance fields, uncertainty fields, or acceptance status could be dropped between scripts.
- A validator gives the rest of the roadmap a firm floor before report and PPT outline polishing.

Suggested next tasks:

1. Add a dependency-free validator for paper/provenance records.
2. Validate `tests/adapter_live_smoke/adapter_live_smoke_records.json`.
3. Validate `tests/adapter_workflow_integration/adapter_workflow_verified.json`.
4. Validate `tests/adapter_workflow_integration/adapter_workflow_enriched.json`.
5. Validate `tests/adapter_workflow_integration/adapter_workflow_scored_papers.json`.
6. Add validator checks to `quick_validate.py`.
7. Update `references/provenance_schema.md` only if implementation and documentation diverge.

## Local Git Policy Until Final Release

- Keep committing local stages.
- Do not push to GitHub.
- Do not create GitHub releases.
- Do not create or move public tags.
- Do not move `v0.3.0-pre`.
- At final release time, decide whether to create a new final tag such as `v0.5.0` from the final commit.
