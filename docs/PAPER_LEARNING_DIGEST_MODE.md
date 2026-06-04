# Paper-Centric Deep Learning Digest Mode

## Purpose

Paper-Centric Deep Learning Digest Mode helps a student or researcher learn a CS research direction paper by paper. It is for methodology understanding, figure-design sense, candidate landscape awareness, paper-to-gap mapping, and idea inspiration.

It is not a pitch deck generator by default. It is not publication-grade literature review automation. The quality target is a high-quality personal learning Markdown digest, approximately 90%+ useful when official/trusted sources are available, with honest uncertainty labels where source coverage is incomplete.

Research Scout Mode and One-Step Research-to-PPT Mode remain available. This mode is the default when the user asks to learn, study, summarize, teach, or build a paper-centric deep learning digest.

## Default Output

- Main output: one complete Markdown file.
- PPTX/PDF: optional exports only when explicitly requested after Markdown review.
- The Markdown must be readable alone and include the source/uncertainty checklist.
- Chinese learning mode should use Chinese explanation while preserving necessary English technical terms and original paper titles.

## Default Language Policy

- Use Chinese for main explanations when the user requests Chinese learning material.
- Keep paper titles in original English.
- Preserve necessary English technical terms such as `knowledge distillation`, `logits`, `feature maps`, `calibration`, `KL divergence`, `ECE`, `NLL`, and `teacher-student mismatch`.
- Venue names remain abbreviations, such as `CVPR 2024`, `ICLR 2024`, and `NeurIPS 2023`.

## Difference From Research Scout Mode

| Mode | Main goal | Default organization | Typical deliverable |
|---|---|---|---|
| Research Scout Mode | Find gaps and feasible ideas | cluster/gap/idea-driven | research report and optional supervisor outline |
| One-Step Research-to-PPT Mode | End-to-end scout from topic to report/outline | topic-to-deliverable workflow | candidate papers, gaps, ideas, report, optional PPT outline |
| Paper-Centric Deep Learning Digest Mode | Learn papers deeply and build methodology / figure-design intuition | selected papers first, then candidates/taxonomy/gaps/ideas | one complete Markdown-only learning digest |

## Default Scope

When the user does not specify:

- Venue scope: CVPR, ICCV, ECCV, NeurIPS/NIPS, ICLR, ICML, AAAI.
- Time preference: recent 3-5 years.
- Older foundational anchors: include only when useful.
- Selected papers: 10-15 by default, max 20 if strongly justified.
- Candidate papers: 30-50 when feasible.
- Exclusions: dataset distillation, dataset condensation, synthetic dataset generation, and coreset construction unless explicitly requested.

## Stage 1: Scope Lock

Parse:

- user topic and keywords;
- venue range;
- time range;
- output language;
- selected paper count;
- candidate paper count;
- exclusions and boundary topics.

If missing, apply defaults and state assumptions briefly near the beginning of the Markdown.

## Stage 2: Source Verification

For every selected paper, require:

- full title;
- authors;
- venue/year;
- paper type;
- official page;
- PDF link;
- code/project link or human-readable code status;
- source confidence.

Rules:

- arXiv is preprint/background only unless independently verified.
- DBLP is metadata-only unless official proceedings evidence exists.
- OpenReview acceptance requires explicit accepted/poster/oral/spotlight evidence.
- CVF verifies CVPR/ICCV/ECCV main proceedings only.
- Do not fabricate links, papers, code repositories, figures, captions, datasets, metrics, formulas, limitations, or results.

## Stage 3: Paper Role Classification

Every record must be labeled as one of:

- selected core;
- candidate;
- background anchor;
- excluded boundary;
- unresolved source row.

The candidate table must not imply all records are selected. Rows without a real title or venue/year must not enter the candidate table; move them to unresolved notes.

## Stage 4: Markdown Deep Reading Generation

Each selected paper section must include:

- full title;
- venue/year;
- authors;
- official link;
- PDF link;
- code/project link or human-readable code status;
- method family;
- 一句话速览;
- 方法专家解读;
- 学生友好解释;
- 5-8 methodology bullets;
- 主图与 Figure Design Analysis;
- 创新点总结;
- 局限与注意点;
- 对后续 idea 的启发;
- 实验与证据简表 with conservative extracted/not-extracted fields.

Use `templates/paper_method_card.md` and `templates/main_figure_analysis_card.md`.

## Figure Policy

- Use real paper figures only when source/caption/image mapping is reliable.
- Embed real figures using local relative Markdown paths only in `research_runs/` outputs.
- Do not commit paper figures to GitHub.
- Missing figures should be cleanly marked as figure pending.
- Do not use ugly placeholder boxes.
- Do not use mismatched images.
- Do not create AI-generated replacement paper figures.
- Figure source/caption details should be compact, preferably in `<details>` blocks.
- Do not expose noisy fields such as `Figure status`, `Local figure path`, or `visual learning use only` in selected overview.

## Code / Project Policy

Use human-readable labels only:

- `Code: GitHub found - README visible`
- `Code: GitHub found - README not confirmed`
- `Code: project page found`
- `Code: paper claims release, link not captured`
- `Code: GitHub page found, but implementation not confirmed`
- `Code: not found in this run`
- `Code: not checked deeply`

Do not show raw labels such as `code_not_found_on_official_page_or_existing_record`, `not_checked`, `light_checked_readme_visible`, `code_link_found_but_readme_not_confirmed`, or `unverified`.

Do not claim reproducibility unless code was actually run. Code execution is normally out of scope.

## Stage 5: Candidate And Synthesis Sections

Final Markdown must include:

- selected papers overview;
- selected papers deep reading;
- candidate papers table;
- candidate method taxonomy;
- Paper-to-Gap Matrix;
- Research Gap Summary;
- Ranked Ideas with Supporting Papers;
- Source Coverage and Uncertainty Checklist;
- final learning advice.

Candidate table requirements:

- real title;
- venue/year;
- role;
- official link;
- PDF link or `PDF: not captured in this run`;
- code/project link when found;
- method family;
- concise Chinese method summary in Chinese learning mode;
- verification note.

No bare `PDF` tokens. No machine code labels.

Gap and idea requirements:

- No `G01/G02/I01/I02` visible labels.
- Use natural-language titles.
- Supporting papers must use full paper titles and links.
- Minimum experiment suggestions should be short and high-level.
- Do not overclaim gaps.

Use `templates/deep_learning_digest_report.md`, `templates/candidate_paper_list.md`, `templates/paper_to_gap_matrix.md`, and `templates/ideas_with_paper_links.md`.

## Stage 6: Strict QA And Repair Loop

Before declaring final readiness, run `templates/markdown_learning_digest_quality_checklist.md`.

QA must verify structure, selected-paper depth, candidate table semantics, source/code labels, figure mapping, gap/idea naming, excluded boundaries, and Git hygiene.

If QA fails:

- Do not declare final-ready.
- Create a targeted repair plan.
- Repair only failing sections.
- Re-run QA.
- Final response must say whether the output is final-ready for personal learning, usable with caveats, or needs manual source/PDF review.

## Required Final Markdown Sections

1. Table of contents
2. 学习范围与使用方式
3. 精选论文总览
4. 精选论文逐篇深度精读
5. 候选论文列表
6. 候选论文方法分类
7. Paper-to-Gap Matrix
8. Research Gap Summary
9. Ranked Ideas with Supporting Papers
10. Source Coverage and Uncertainty Checklist
11. 最终学习建议

## Cautions

- Prefer `not captured`, `not extracted in this run`, `figure pending`, and `not checked deeply` over hallucinated completeness.
- Candidate papers do not need figure extraction, but they still need source verification.
- Methodology analysis is weaker if only title/abstract metadata was inspected.
- Do not treat arXiv-only papers as accepted conference papers.
- Do not generate PPTX/PDF by default.
