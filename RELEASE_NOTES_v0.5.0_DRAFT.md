# cs-top-conference-research-scout v0.5.0 Draft Release Notes

This is a draft for a future public `v0.5.0` release. It has not been pushed, tagged, or published.

`cs-top-conference-research-scout` is a controlled Agent Skill workflow for computer science research scouting. It helps users plan source-prioritized searches, preserve paper provenance, screen candidate papers, cluster literature, build evidence-grounded Gap Evidence Matrices, generate and rank feasible research ideas, and produce Markdown research reports and supervisor-meeting PPT outlines.

This release is not a live search engine and not a publication-ready literature review generator. All research outputs require human verification against official or trusted sources before academic use.

## What Is New Since v0.2.0-pre

- Optional no-key live-source adapter MVP for DBLP, ACL Anthology, OpenReview, CVF, and arXiv.
- Shared source/paper/provenance record schema.
- Local JSON cache for adapter responses under `.cache/source_adapters/`.
- Dependency-free schema and provenance validator.
- Adapter-to-workflow integration checks.
- Adapter-aware Markdown report generation.
- Adapter-aware Markdown PPT outline generation.
- Concise usage, workflow, and validation guides.
- Public-facing prompt examples for adapter-assisted, offline, RAG reliability, medical imaging, and report/PPT outline workflows.
- Local final-release readiness documentation.

## Adapter MVP

Implemented adapters:

- DBLP: bibliographic metadata and partial venue/year/title verification.
- ACL Anthology: ACL-family page metadata and paper type, including main vs Findings/demo distinction.
- OpenReview: accepted/poster/oral/spotlight status only when explicit.
- CVF: CVPR/ICCV/ECCV main proceedings verification only when page context is clear.
- arXiv: preprint metadata only; arXiv-only records remain `preprint_only`.

Adapters are optional provenance helpers. They do not replace official source review, full-PDF reading, or human judgment.

## Validation Summary

Expected local validation before release:

- `python quick_validate.py`
- `python tests/run_adapter_fixture_tests.py`
- `python tests/run_record_validation_tests.py`
- all helper script `--help` commands
- v0.2-style script smoke chain
- adapter-to-workflow integration artifact assertions
- report generation hardening smoke test
- PPT outline hardening smoke test
- documentation grep for overclaiming language
- `git diff -- examples/demo_outputs`
- local check for caches, bytecode, temporary files, PPTX files, private keys, env files, or staged secrets

Fixture tests are the default reproducible validation path. Live smoke and integration smoke tests are sanity checks only.

## Controlled Demos

The repository includes two controlled demo outputs with audits:

- Medical image classification demo
- RAG reliability demo

These demos demonstrate workflow behavior and evidence hygiene. They are not publication-ready literature reviews.

## Important Limitations

- Not a live search engine.
- Not a publication-ready literature review generator.
- No publication-grade guarantee.
- No automatic full-PDF reading.
- No automatic code repository reproducibility inspection.
- No default PPTX generation.
- No Semantic Scholar or OpenAlex adapters.
- No Zotero/BibTeX export.
- No citation-count-first ranking.
- No paid API dependency.

## Deferred Features

- Semantic Scholar and OpenAlex enrichment adapters.
- Full-PDF reading.
- Code reproducibility inspection.
- Default PPTX generation.
- Zotero/BibTeX export.
- Heavier duplicate detection or embedding-based semantic deduplication.
- CI packaging after the local validation workflow stabilizes.

## Human Verification Requirement

Before academic use, users must manually verify accepted venue status, paper type, source URLs, dataset claims, code links, metrics, and any major research claims against official or trusted sources.

