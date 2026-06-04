# CS TopConf Research Scout

[English](README.md) | [简体中文](README.zh-CN.md)

![License](https://img.shields.io/badge/license-Apache--2.0-blue)
![Version](https://img.shields.io/badge/version-v0.5.0-brightgreen)
![Python](https://img.shields.io/badge/python-3.x-blue)
![Agent Skill](https://img.shields.io/badge/agent%20skill-Codex%20%7C%20Claude%20Code%20%7C%20Cursor-purple)
![Status](https://img.shields.io/badge/status-controlled%20workflow-orange)

From research topics to verified papers, Markdown-only learning digests, evidence-backed gaps, ranked ideas, and optional supervisor-ready PPT outlines.

`cs-top-conference-research-scout` is a reusable Agent Skill for computer science research scouting and paper-centric self-learning. It helps Codex, Claude Code, Cursor, and similar AI coding/research agents structure top-conference literature search, paper verification, candidate screening, methodology learning, figure-design analysis, gap analysis, idea generation, Markdown report writing, and optional academic PPT outline creation.

## Why This Project Is Useful

- Reduces prompt engineering burden for literature scouting and idea mining.
- Prevents arXiv/preprint confusion by keeping accepted venue status explicit.
- Forces research gaps to be supported by traceable evidence.
- Avoids idea hallucination by allowing weak ideas to be rejected.
- Turns literature review work into standalone Markdown learning notes and optional supervisor-ready outline material.
- Works with Codex, Claude Code, Cursor, and similar agents that can follow `SKILL.md`.

## What This Project Is

- A controlled research-scouting workflow for computer science topics.
- A reusable Agent Skill with `SKILL.md`, references, templates, examples, tests, and safe local helper scripts.
- A one-step topic-to-report workflow when the user provides a topic and optional venue/time scope, with optional PPT outline export.
- A Markdown-only Paper-Centric Deep Learning Digest workflow for learning important papers, methodology, figure-design sense, candidate landscape, gaps, and idea inspiration.
- A provenance-preserving workflow with optional no-key adapters for DBLP, ACL Anthology, OpenReview, CVF, and arXiv.

## What This Project Is Not

- Not a live search engine.
- Not publication-grade automation.
- Not a publication-ready literature review generator.
- Not a replacement for human verification, full paper reading, supervisor judgment, or domain expertise.
- Not a code reproducibility inspector.

All generated research outputs require human verification against official or trusted sources before use in a thesis proposal, manuscript, presentation, or supervisor decision.

## One-Step Quick Start

Minimum input: a research topic or direction.

Recommended input: topic, keywords, venue scope, time window, paper-type rules, arXiv policy, PPTX preference, and compute/resource constraints.

Copyable prompt for Codex / Claude Code / Cursor:

```text
Use cs-top-conference-research-scout to scout [TOPIC] from [VENUES] during [YEARS]. Find candidate papers, select at least 10 core papers if enough verified papers exist, build a Gap Evidence Matrix, rank research ideas, and produce a final Markdown report. Generate a supervisor-meeting PPT outline, PPTX, or PDF only if explicitly requested. Preserve provenance and uncertainty.
```

Expected one-step outputs:

- candidate paper pool;
- at least 10 core papers when enough verified and relevant papers exist;
- explanation when fewer than 10 verified highly relevant papers are found;
- paper clusters;
- Gap Evidence Matrix;
- ranked research ideas;
- final Markdown report;
- optional supervisor-meeting PPT outline;
- PPTX only if explicitly requested and PPTX-capable tooling is available.

## Learning Digest Mode

Research Scout Mode finds gaps and research ideas. Paper-Centric Learning Digest Mode helps users learn a direction paper by paper. Its default final output is one complete Markdown file, not a pitch deck.

Use Learning Digest Mode when you want to build methodology sense and figure-design sense:

- paper-by-paper method cards;
- methodology and main figure analysis;
- method taxonomy table;
- paper-to-gap matrix;
- Gap Evidence Matrix;
- ranked ideas with supporting paper names and links;
- learning-oriented Markdown notes.
- optional PPT outline only when requested.

Main figure analysis requires official PDF, official paper page, or user-provided figure inspection. If a reliable figure image/caption mapping is not available, the digest should use a clean figure-pending note instead of a placeholder or mismatched image.

### Learning Digest Mode v2: Paper-Centric Deep Learning

Learning Digest Mode v2 is not just gap and idea finding. It is a paper-first deep learning workflow for understanding methodology, real main figures, figure-design patterns, method families, paper-to-gap mapping, and idea inspiration.

- Selected papers and candidate papers are separated: selected papers receive deeper methodology, figure design analysis, evidence tables, and paper-specific idea inspiration; candidate papers receive verified metadata, role classification, method family, and uncertainty notes.
- Selected papers should include true main figure sources when available: figure number, original caption, official PDF/page source, embedded local figure only inside local `research_runs/` outputs, and a clean figure-pending note when needed.
- Candidate tables distinguish `selected core`, `candidate`, `background anchor`, `excluded boundary`, and unresolved rows. They must not imply all records are selected.
- Candidate tables use real PDF links or `PDF: not captured in this run`, and human-readable code labels only.
- Gaps and ideas use natural-language names and cite supporting papers by full title, venue/year, and link.
- Coverage is described as comprehensive within checked official/trusted sources, not absolute completeness.
- Figure-embedded outputs and paper figures should stay local under `research_runs/` and should not be committed to GitHub.
- A strict Markdown quality gate and targeted repair loop must pass before the digest is called final-ready for personal learning.

See [Paper-Centric Deep Learning Digest Mode](docs/PAPER_LEARNING_DIGEST_MODE.md), the [Markdown digest quality gate](templates/markdown_learning_digest_quality_checklist.md), and the [prompt examples](examples/paper_learning_digest_prompt.md).

## Workflow

```mermaid
flowchart TB
    subgraph Input["Input Layer"]
        A["Topic"]
        B["Keywords"]
        C["Venue Scope"]
        D["Years"]
    end

    subgraph Evidence["Evidence Layer"]
        E["Source Search"]
        F["Venue & Paper-Type Verification"]
        G["Provenance + Uncertainty Tracking"]
    end

    subgraph Synthesis["Synthesis Layer"]
        H["Candidate Pool"]
        I["Core Paper Selection"]
        J["Paper Clusters"]
        K["Gap Evidence Matrix"]
        L["Ranked Ideas"]
    end

    subgraph Deliverables["Deliverable Layer"]
        M["Markdown Report"]
        N["Supervisor PPT Outline"]
        O["Optional PPTX"]
    end

    A --> E
    B --> E
    C --> F
    D --> F
    E --> H
    F --> H
    G --> K
    G --> L
    H --> I
    I --> J
    J --> K
    K --> L
    L --> M
    M --> N
    N --> O
    G -. "trust guard" .-> M
    G -. "trust guard" .-> N
```

## Example Commands

Clone:

```bash
git clone https://github.com/33hzs/cs-top-conference-research-scout.git
cd cs-top-conference-research-scout
```

Validate locally:

```bash
python quick_validate.py
python tests/run_adapter_fixture_tests.py
python tests/run_record_validation_tests.py
```

One-step prompt:

```text
Use cs-top-conference-research-scout in one-step research-to-PPT mode for RAG evaluation and retrieval-augmented generation reliability. Scope: SIGIR, ACL, EMNLP, NAACL, WWW, KDD, ICLR, NeurIPS, 2021-2026. Include arXiv only as supplementary evidence. Produce candidate papers, core papers, clusters, gaps, ranked ideas, a Markdown report, and a supervisor-meeting PPT outline.
```

Optional adapter-assisted commands:

```bash
python scripts/search_sources.py --source dblp --query "Self-RAG" -o results.json
python scripts/verify_papers.py candidate_papers.json --sources dblp,acl,openreview,cvf -o verified.json
python scripts/enrich_papers.py verified.json --sources dblp,arxiv -o enriched.json
python scripts/validate_records.py enriched.json
```

Offline workflow commands:

```bash
python scripts/normalize_papers.py raw_papers.json -o normalized_papers.json
python scripts/score_papers.py normalized_papers.json -o scored_papers.json
python scripts/score_gaps.py gaps.json -o scored_gaps.json
python scripts/deduplicate_ideas.py idea_seeds.json -o merged_ideas.json
python scripts/score_ideas.py merged_ideas.json -o ranked_ideas.json
python scripts/export_markdown_report.py --papers scored_papers.json --gaps scored_gaps.json --ideas ranked_ideas.json -o final_report.md
python scripts/build_ppt_outline.py --papers scored_papers.json --gaps scored_gaps.json --ideas ranked_ideas.json -o ppt_outline.md
```

## Example Output Tree

Generated research runs should stay outside `examples/demo_outputs/` unless explicitly audited as generic repository demos.

```text
research_runs/<topic>/
+-- research_plan.md
+-- candidate_papers.json
+-- scored_papers.json
+-- gap_evidence_matrix.md
+-- ranked_ideas.md
+-- final_report.md
+-- ppt_outline.md
```

`research_runs/` is ignored by Git by default so user-specific pilot runs are not published accidentally.

## Feature Matrix

| Capability | Status | Notes |
|---|---:|---|
| One-step research-to-PPT | Supported | Topic plus optional scope can drive the workflow. |
| Adapter MVP | Supported | DBLP, ACL Anthology, OpenReview, CVF, arXiv. |
| Markdown report | Supported | Adapter-aware provenance summaries. |
| PPT outline | Supported | Supervisor-meeting style, cluster/gap/idea-driven. |
| PPTX generation | Optional / not default | Only when explicitly requested and tooling exists. |
| Full-PDF reading | Deferred | Human reading remains required. |
| Code reproducibility inspection | Deferred | Code links are listed cautiously unless explicitly inspected. |
| Semantic Scholar / OpenAlex | Deferred | Future enrichment only; not acceptance verification. |

## Trust Model And Evidence Hygiene

- arXiv-only papers remain `preprint_only` or supplementary evidence.
- DBLP verifies bibliographic metadata and is treated as metadata/partial verification when official proceedings context is ambiguous.
- OpenReview requires explicit accepted/poster/oral/spotlight status before acceptance claims.
- CVF verifies only clear CVPR/ICCV/ECCV main proceedings pages.
- ACL Findings/demo/workshop/non-main records remain distinct from main conference papers.
- GitHub/code links are unverified unless directly matched to the paper.
- Uncertainty, source provenance, verified fields, and uncertain fields should remain visible in outputs.
- Citation counts are weak signals and must not dominate rankings.

## Who Should Use This

- Graduate students preparing supervisor meetings or thesis proposals.
- Researchers exploring unfamiliar CS areas.
- Research groups comparing possible project directions.
- AI coding/research agents that need a disciplined literature-to-idea workflow.

## Documentation

- [Docs index](docs/README.md)
- [GitHub quickstart](docs/GITHUB_QUICKSTART.md)
- [Usage guide](docs/USAGE_GUIDE.md)
- [One-step research-to-PPT workflow](docs/ONE_STEP_RESEARCH_TO_PPT.md)
- [Paper-centric learning digest mode](docs/PAPER_LEARNING_DIGEST_MODE.md)
- [Markdown learning digest quality checklist](templates/markdown_learning_digest_quality_checklist.md)
- [Workflow overview](docs/WORKFLOW_OVERVIEW.md)
- [Validation guide](docs/VALIDATION_GUIDE.md)
- [v0.5.0 release notes](RELEASE_NOTES_v0.5.0_DRAFT.md)
- [Final v0.5.0 release readiness checklist](FINAL_RELEASE_READINESS_v0.5.0.md)

## Examples

- [One-step research-to-PPT](examples/one_step_research_to_ppt_prompt.md)
- [Paper-centric learning digest](examples/paper_learning_digest_prompt.md)
- [Adapter-assisted literature scout](examples/adapter_assisted_literature_scout_prompt.md)
- [Verified RAG reliability scout](examples/verified_rag_reliability_scout_prompt.md)
- [Medical image classification with adapter help](examples/medical_image_classification_adapter_prompt.md)
- [Report and PPT outline from existing records](examples/report_and_ppt_outline_prompt.md)
- [No-adapter offline workflow](examples/no_adapter_offline_workflow_prompt.md)

Controlled demo outputs:

- [Medical image classification demo](examples/demo_outputs/medical_image_classification_demo/)
- [RAG reliability demo](examples/demo_outputs/rag_reliability_demo/)

The controlled demos demonstrate workflow behavior, not exhaustive coverage or publication-ready scholarship.

## Default Venue Scope

Tier S defaults include CVPR, ICCV, ECCV, NeurIPS, ICML, ICLR, ACL, EMNLP, SIGIR, KDD, WWW/The Web Conference, CHI, SIGMOD, VLDB, ICSE, and MICCAI.

Tier A defaults include AAAI, IJCAI, WACV, NAACL, COLING, CIKM, WSDM, ICDM, UbiComp, UIST, FSE, ASE, OOPSLA, and ICDE.

Users can override venues and tiers for a specific run.

## FAQ

### Can it generate PPTX?

PPTX is optional and not generated by default. The skill produces a Markdown PPT outline first. Convert to PPTX only when the user explicitly requests it and PPTX-capable tooling is available.

### What is the default output for learning mode?

One complete Markdown-only paper-centric learning digest. PPTX/PDF exports are optional and should be generated only after explicit user request.

### Can it guarantee all relevant papers?

No. It structures search and verification, but it cannot guarantee complete coverage. Human verification and additional source review are required.

### Can I use arXiv papers?

Yes, as supplementary evidence. arXiv-only papers must not be labeled as accepted top-conference papers unless acceptance is independently verified from an official or trusted source.

### What if fewer than 10 core papers are found?

The skill should report the shortage and use verified direct plus adjacent/foundational papers. It should not fabricate papers to satisfy the count.

### Does it run code repositories?

No. It may record code links, but code repository reproducibility inspection is deferred and code links are unverified unless explicitly checked.

### Does it need API keys?

No. The adapter MVP is no-key by default. Paid API keys are not required.

## Trust-By-Design Boundaries

- Controlled workflow skill, not a live literature-search engine.
- Not a publication-ready literature review generator.
- No publication-grade guarantee.
- No automatic full-PDF reading.
- No automatic code reproducibility inspection.
- No default PPTX generation.
- No Semantic Scholar or OpenAlex adapters.
- No Zotero/BibTeX export.
- No citation-count-first ranking.

## Safety And Security

- Review `SKILL.md` and scripts before installing any third-party skill.
- Do not expose SSH keys, API keys, browser passwords, wallet files, or private documents.
- Prefer read-only workflows for literature search.
- Do not commit API keys or private paper notes to GitHub.

See [SECURITY.md](SECURITY.md) and [tests/security_checklist.md](tests/security_checklist.md).

## License And Attribution

This project is newly written and released under Apache-2.0.

During creation, workflow patterns from K-Dense-AI scientific research skills and Gabberflast academic presentation skill were inspected for conceptual inspiration: modular `SKILL.md` design, staged research workflow, citation verification emphasis, and academic slide principles such as action titles and evidence-driven presentation. No large text blocks, code, templates, or proprietary content were copied.

License audit notes:

- K-Dense-AI `scientific-agent-skills`: repository-level MIT license; inspected skill metadata also indicated MIT.
- Gabberflast `academic-pptx-skill`: README states MIT, but inspected `SKILL.md` indicated proprietary terms and referenced a `LICENSE.txt` that was not retrievable during inspection. This repository therefore uses only high-level conceptual inspiration from that project.
