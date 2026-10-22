# Changelog

## 0.5.1 - 2026-10-21

- Maintenance release: resumed active maintenance of the project.
- Reviewed project documentation and release metadata for currency; documentation set (README, guides, examples) confirmed aligned with the v0.5.x workflows.
- No functional changes to the research scout or learning digest workflows.

## 0.5.0 - 2026-06-03

- Added one-step research-to-PPT workflow guidance for Codex, Claude Code, Cursor, and similar agents.
- Prepared final public-facing documentation and usage examples for `v0.5.0`.
- Added concise usage, workflow, and validation guides.
- Added adapter-assisted, offline, RAG reliability, medical imaging, and report/PPT outline prompt examples.
- Added v0.5.0 release notes and final release readiness checklist.
- Added optional live-source adapter MVP for DBLP, ACL Anthology, OpenReview, CVF, and arXiv.
- Added dependency-free schema/provenance validation.
- Hardened adapter-aware Markdown report generation.
- Hardened adapter-aware PPT outline generation.
- Kept `examples/demo_outputs/` unchanged and retained all non-publication-ready demo caveats.

## 0.3.0-pre - 2026-06-02

- Added optional live-source adapter MVP for DBLP, ACL Anthology, OpenReview, CVF, and arXiv.
- Added shared dataclass schemas for source records, paper records, verification results, and provenance entries.
- Added local JSON cache under `.cache/source_adapters/` with `--no-cache` and `--refresh` support.
- Added adapter CLI scripts: `search_sources.py`, `verify_papers.py`, and `enrich_papers.py`.
- Added fixture-based adapter tests that require no live network.
- Added a small adapter-assisted live smoke sanity check and hardened URL/ID lookup behavior, while keeping adapters as provenance helpers rather than publication-grade verification.
- Added a small adapter-to-workflow integration sanity check showing verified/enriched records can flow into scoring and report generation without changing controlled demo outputs.
- Added dependency-free schema/provenance validation to catch provenance drift while allowing labeled partial or uncertain records.
- Hardened Markdown report generation to summarize adapter provenance, uncertainty, source links, and caution labels without raw provenance dumps.
- Hardened PPT outline generation to summarize adapter evidence hygiene while keeping the deck cluster/gap/idea-driven and Markdown-only.
- Added live-source adapter policy and provenance schema references.
- Preserved v0.2.0-pre local scripts, templates, and controlled demo outputs unchanged.
- Deferred Semantic Scholar, OpenAlex, full-PDF reading, code reproducibility inspection, PPTX generation, and Zotero/BibTeX export.

## 0.2.0-pre - 2026-06-02

- Prepared v0.2.0 pre-release status language and release checklist.
- Added two controlled real demo outputs under `examples/demo_outputs/`.
- Added medical image classification demo with audit-and-revision workflow.
- Revised the medical demo with stricter core/anchor separation: 7 direct/low-label core papers plus foundational/adjacent anchors.
- Added RAG reliability demo as a second-domain generalization test.
- Audited and revised the RAG demo with evidence downgrading: 13 direct-core papers after audit.
- Explicitly labeled CRAG and ClashEval as NeurIPS Datasets and Benchmarks benchmark/core anchors in the RAG demo.
- Demonstrated demo evidence downgrading, weak-support separation, and paper-type hygiene across two domains.
- Added demo README files and top-level demo-output caveats.
- Retained known limitations: no live API adapters, no automatic full-PDF reading, no automatic code reproducibility verification, no publication-grade guarantee, and no default PPTX generation.

## 0.1.0 - 2026-06-02

- Initial GitHub-ready skill repository.
- Added CS top-conference venue defaults, source priority, verification policy, screening rubric, reading framework, gap analysis framework, idea generation and scoring rubrics, PPT outline template, templates, scripts, demos, and tests.
