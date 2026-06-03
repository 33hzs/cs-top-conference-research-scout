# CS Top Conference Research Scout

`cs-top-conference-research-scout` is a reusable Agent Skill for computer science research scouting. It helps an AI research agent search top-tier CS conference literature, verify paper status, screen and cluster papers, identify evidence-grounded research gaps, generate feasible research ideas, rank those ideas, and draft a clear academic presentation outline.

Version `0.5.0` is a mature controlled workflow release that preserves conservative evidence-hygiene boundaries. The repository provides workflow rules, rubrics, templates, tests, local helper scripts, two controlled real demo outputs with audits, one-step research-to-PPT guidance, and an optional minimal live-source adapter MVP for DBLP, ACL Anthology, OpenReview, CVF, and arXiv. It is not a live search engine and does not provide publication-grade automation.

All generated research outputs require human verification against official or trusted sources before being used in a thesis proposal, manuscript, presentation, or supervisor decision. This skill is not a publication-ready literature review generator.

The repository is designed for Claude Code, Codex, Cursor, and other agents that support `SKILL.md`-style workflows.

## Who Should Use It

- Graduate students preparing a thesis proposal or supervisor meeting
- Researchers exploring a new CS topic
- Research groups comparing directions before committing compute
- AI coding/research agents that need a disciplined literature-to-idea workflow

## What It Produces

- Research scope and assumptions
- Search strategy and source provenance
- Candidate paper table
- Paper screening scores and categories
- Core paper cards
- Paper cluster matrix
- Gap Evidence Matrix
- Paper-level idea seeds
- Merged and ranked research ideas
- Minimum viable experiment plan
- Academic PPT outline with speaker notes
- Optional PPTX plan when a PPTX-capable tool is available

## v0.5.0 Release Status

This release is suitable for controlled research-scouting demos, source-verification experiments, one-step research-to-PPT workflows, and agent workflow testing. It is not v1.0-ready and does not provide publication-grade automation.

What works:

- Skill activation and workflow structure
- CS top-conference venue filtering
- Source-prioritized search strategy
- Paper-type separation
- Candidate screening and tiering
- Gap Evidence Matrix
- Idea seed generation and idea ranking
- PPT outline generation
- Local safe helper scripts
- Two controlled real demos with audits
- Optional no-key adapter MVP for DBLP, ACL Anthology, OpenReview, CVF, and arXiv
- Local JSON cache under `.cache/source_adapters/`
- Small adapter-assisted live smoke sanity check under `tests/adapter_live_smoke/`
- Small adapter-to-workflow integration sanity check under `tests/adapter_workflow_integration/`
- Local dependency-free schema/provenance validation for adapter and workflow outputs
- Adapter-aware Markdown report generation that summarizes provenance without raw source dumps
- Adapter-aware PPT outline generation with evidence-hygiene summaries and cautious paper labels
- One-step research-to-PPT workflow guidance for Codex, Claude Code, Cursor, and similar agents

What does not work yet:

- No automatic full-PDF reading
- No automatic code reproducibility verification
- No publication-grade guarantee
- No default PPTX generation
- No Semantic Scholar or OpenAlex adapters yet
- No Zotero/BibTeX export yet
- Citation counts are not used as a primary ranking signal

Controlled demo outputs:

- [Medical image classification demo](examples/demo_outputs/medical_image_classification_demo/)
- [RAG reliability demo](examples/demo_outputs/rag_reliability_demo/)

Both demos are marked **keep after revision** after audit. They demonstrate workflow behavior, not exhaustive coverage or publication-ready scholarship.

## Documentation

- [Usage guide](docs/USAGE_GUIDE.md)
- [One-step research-to-PPT workflow](docs/ONE_STEP_RESEARCH_TO_PPT.md)
- [Workflow overview](docs/WORKFLOW_OVERVIEW.md)
- [Validation guide](docs/VALIDATION_GUIDE.md)
- [v0.5.0 release notes](RELEASE_NOTES_v0.5.0_DRAFT.md)
- [Final v0.5.0 release readiness checklist](FINAL_RELEASE_READINESS_v0.5.0.md)

## One-Step Use With Codex / Claude Code

Copyable prompt:

```text
Use cs-top-conference-research-scout to scout [TOPIC] from [VENUES] during [YEARS]. Find candidate papers, select at least 10 core papers if enough verified papers exist, build a gap evidence matrix, rank research ideas, and generate a supervisor-meeting PPT outline. Generate PPTX only if supported. Preserve provenance and uncertainty.
```

Minimum input is a research topic or direction. Add keywords, venue scope, time window, paper-type rules, arXiv policy, PPTX preference, and compute constraints when they matter.

If fewer than 10 verified highly relevant papers exist, the skill should report the shortage and use verified direct plus adjacent/foundational papers rather than fabricating papers.

## Optional Live-Source Adapter MVP

v0.5.0 includes optional adapter scripts:

```bash
python scripts/search_sources.py --source dblp --query "Self-RAG" -o results.json
python scripts/verify_papers.py candidate_papers.json --sources dblp,acl,openreview,cvf -o verified.json
python scripts/enrich_papers.py candidate_papers.json --sources dblp,arxiv -o enriched.json
```

Adapters are no-key by default and use public sources. They fail softly, preserve provenance, and mark uncertainty instead of fabricating fields.

Trust rules:

- DBLP verifies bibliographic metadata such as title, venue, and year; it is not full official proceedings proof when ambiguous.
- ACL Anthology verifies ACL-family venue, year, paper type, and Anthology URL, including main vs Findings/demo distinction.
- OpenReview verifies accepted/poster/oral/spotlight status only when explicit.
- CVF verifies CVPR/ICCV/ECCV accepted main proceedings pages only when page context is clear.
- arXiv verifies preprint metadata only and can never verify accepted conference status.

Semantic Scholar and OpenAlex are deferred to a later release and must not be used as acceptance-verification sources in v0.5.0.

Small adapter-assisted smoke tests are recorded in `tests/adapter_live_smoke/` and `tests/adapter_workflow_integration/`. They check known-paper behavior and adapter-to-workflow compatibility, including an arXiv-only preprint case. These are sanity checks only: fixture-based tests remain the default reproducible validation path, and live adapter outputs remain provenance helpers rather than publication-grade verification. The controlled demo outputs under `examples/demo_outputs/` were not modified by these adapter smoke tests.

Schema/provenance validation is available with `scripts/validate_records.py`. It is local and dependency-free, allows partial or uncertain records when they are labeled, and catches provenance drift across verify, enrich, score, and report workflows. Passing validation does not prove publication-grade correctness; human verification against official sources is still required.

Markdown report generation with `scripts/export_markdown_report.py` can summarize adapter provenance, verified fields, uncertain fields, source links, and status cautions. arXiv/preprint-only, DBLP metadata-only, and non-main records remain visibly cautious. This reporting layer supports review; it does not replace full source verification or paper reading.

PPT outline generation with `scripts/build_ppt_outline.py` can summarize adapter evidence hygiene, including verification-status counts, paper-type counts, cautious labels for preprints and metadata-only records, and backup paper-card suggestions. The outline remains cluster/gap/idea-driven and presentation-only; PPTX is not generated by default, and the outline does not replace source verification.

## Installation

Copy the `cs-top-conference-research-scout/` folder into your agent's skills directory, or keep it in a project repository and explicitly ask the agent to use it.

Example:

```bash
cp -r cs-top-conference-research-scout ~/.codex/skills/
```

For Claude Code, Codex, Cursor, or similar tools, ensure the folder contains `SKILL.md` at its root.

## Quick Start: Codex

Copy the folder into your Codex skills directory or keep it in the workspace and ask:

```text
Use the skill at ./cs-top-conference-research-scout to scout my topic. Do not run a real search until you state the plan and source assumptions.
```

## Quick Start: Claude Code

Place the folder where Claude Code can read it, then ask:

```text
Use cs-top-conference-research-scout for a top-conference CS literature scout. Start by reading SKILL.md and only the relevant references.
```

## Example Use

```text
Use cs-top-conference-research-scout to scout recent Tier S/A papers on lightweight Vision Transformers for medical image classification from 2021-2026. Include arXiv only as supplementary evidence, prioritize papers with code, generate a research report and supervisor-meeting PPT outline.
```

More examples are in `examples/`.

Additional public-facing examples:

- [Adapter-assisted literature scout](examples/adapter_assisted_literature_scout_prompt.md)
- [Verified RAG reliability scout](examples/verified_rag_reliability_scout_prompt.md)
- [Medical image classification with adapter help](examples/medical_image_classification_adapter_prompt.md)
- [Report and PPT outline from existing records](examples/report_and_ppt_outline_prompt.md)
- [No-adapter offline workflow](examples/no_adapter_offline_workflow_prompt.md)
- [One-step research-to-PPT](examples/one_step_research_to_ppt_prompt.md)

## Default Venue Scope

The skill includes default top-CS venue tiering:

- Tier S: CVPR, ICCV, ECCV, NeurIPS, ICML, ICLR, ACL, EMNLP, SIGIR, KDD, WWW/The Web Conference, CHI, SIGMOD, VLDB, ICSE, MICCAI
- Tier A: AAAI, IJCAI, WACV, NAACL, COLING, CIKM, WSDM, ICDM, UbiComp, UIST, FSE, ASE, OOPSLA, ICDE

Users can override the venue list and tiers for a specific run.

## Expected Outputs

The default output is a Markdown research report plus a PPT outline. PPTX generation is intentionally second-stage: the skill first builds a coherent evidence-driven outline, then uses a separate PPTX-capable tool only if requested.

## Limitations

- v0.5.0 is a controlled workflow repository with optional adapters, not a live literature-search engine.
- Adapter outputs are aids for provenance and verification, not a substitute for human review.
- API keys are not required.
- Semantic Scholar and OpenAlex adapters are deferred.
- It does not perform automatic full-PDF reading.
- It does not automatically inspect code repositories for reproducibility.
- It is not a publication-ready literature review generator.
- The skill does not guarantee complete coverage without live source access.
- Citation counts and code availability may be stale unless checked at execution time.
- It is a research scouting workflow, not a substitute for expert review.
- It does not treat arXiv-only papers as accepted top-conference papers unless acceptance is independently verified.
- Helper scripts score structured inputs; they do not perform live API search by default.

## Roadmap

- Harden optional public adapters and add more fixture-based tests.
- Add Semantic Scholar and OpenAlex enrichment adapters after the MVP stabilizes.
- Add BibTeX and CSL export.
- Add official-proceedings URL helpers for major CS venues.
- Add stronger duplicate detection with optional embeddings when available.
- Add deeper paper-card extraction and optional PDF reading workflows.
- Add reproducibility-oriented code repository inspection workflow.
- Add CI tests for script behavior and schema validation.

## Safety and Security Notes

- Review `SKILL.md` and scripts before installing any third-party skill.
- Do not expose private SSH keys, API keys, browser passwords, wallet files, or personal documents.
- Use read-only workflows for literature search whenever possible.
- Do not commit API keys or private paper notes to GitHub.

See `SECURITY.md` and `tests/security_checklist.md`.

## License and Attribution

This project is newly written and released under Apache-2.0.

During creation, the workflow patterns of K-Dense-AI scientific research skills and Gabberflast academic presentation skill were inspected for conceptual inspiration: modular `SKILL.md` design, staged research workflow, citation verification emphasis, and academic slide principles such as action titles and evidence-driven presentation. No large text blocks, code, templates, or proprietary content were copied.

License audit notes:

- K-Dense-AI `scientific-agent-skills` repository: MIT license at repository level; inspected skill metadata also indicated MIT.
- Gabberflast `academic-pptx-skill`: README states MIT, but inspected `SKILL.md` indicated proprietary terms and referenced a `LICENSE.txt` that was not retrievable during inspection. This repository therefore uses only high-level conceptual inspiration from that project.

## Repository Status

GitHub release files are included: `LICENSE`, `SECURITY.md`, `CONTRIBUTING.md`, `CHANGELOG.md`, `RELEASE_CHECKLIST.md`, `VERSION`, `.gitignore`, tests, examples, templates, adapters, and helper scripts. The repository is ready for controlled `v0.5.0` release, not v1.0 publication claims.
