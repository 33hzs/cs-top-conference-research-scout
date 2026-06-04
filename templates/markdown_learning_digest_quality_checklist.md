# Markdown Learning Digest Quality Checklist

Use this checklist before declaring a Paper-Centric Deep Learning Digest final-ready. If any required check fails, create a targeted repair plan, repair only failing sections, and re-run the checklist.

## File And Format

- [ ] Final Markdown exists and is non-empty.
- [ ] Main output is Markdown-only by default.
- [ ] No PPTX/PDF was generated unless explicitly requested.
- [ ] CJK count > 0 for Chinese mode.
- [ ] No widespread `????`.
- [ ] No standalone `?` bullet issue.
- [ ] No visible `P01/P02/G01/I01` style labels.
- [ ] No `Method in 1-2 sentences` heading.

## Required Structure

- [ ] Table of contents exists.
- [ ] 学习范围与使用方式 exists.
- [ ] 精选论文总览 exists.
- [ ] 精选论文逐篇深度精读 exists.
- [ ] 候选论文列表 exists.
- [ ] 候选论文方法分类 exists.
- [ ] Paper-to-Gap Matrix exists.
- [ ] Research Gap Summary exists.
- [ ] Ranked Ideas with Supporting Papers exists.
- [ ] Source Coverage and Uncertainty Checklist exists.
- [ ] 最终学习建议 exists.

## Selected Overview

- [ ] Uses columns: No., Full title, Venue/year, Method family, Code / project, Main learning value.
- [ ] Does not contain `Figure status`.
- [ ] Does not contain `Why selected`.
- [ ] Does not contain `Local figure path`.
- [ ] Does not contain machine-style code labels.

## Selected Paper Sections

Every selected paper must pass the following checks.

For every selected paper:

- [ ] Full title is present.
- [ ] Venue/year is present.
- [ ] Authors are present.
- [ ] Official link is present.
- [ ] PDF link or explicit PDF-not-captured status is present.
- [ ] Code/project link or human-readable code status is present.
- [ ] Method family is present.
- [ ] 一句话速览 exists.
- [ ] 方法专家解读 exists and is paper-specific.
- [ ] 学生友好解释 exists and is clear.
- [ ] Methodology 拆解 has 5-8 substantive paper-specific bullets.
- [ ] 实验与证据简表 exists and uses conservative extracted/not-extracted fields.
- [ ] 主图与 Figure Design Analysis exists.
- [ ] 创新点总结 exists and is paper-specific.
- [ ] 局限与注意点 exists and does not repeat generic formal-use caveats across many papers.
- [ ] 对后续 idea 的启发 exists and is paper-specific.

## Figure QA

- [ ] Embedded figure paths exist where used.
- [ ] Embedded figures are real paper figures.
- [ ] Source/caption/image mapping has no known mismatch.
- [ ] Figure source/caption details are compact, preferably in `<details>` blocks.
- [ ] Figure pending sections are clean.
- [ ] No ugly placeholder boxes.
- [ ] No AI-generated replacement paper figures.
- [ ] No noisy fields such as `Figure status`, `Local figure path`, or `visual learning use only`.

## Candidate QA

- [ ] Candidate section exists with target 30-50 records when feasible.
- [ ] Candidate table distinguishes selected core / candidate / background anchor / excluded boundary.
- [ ] Candidate rows have real title, venue/year, and source link.
- [ ] Rows missing title or venue/year are moved to unresolved notes.
- [ ] PDF column has real PDF links or `PDF: not captured in this run`.
- [ ] No bare `PDF` token in candidate PDF column.
- [ ] Code/project status is human-readable.
- [ ] No machine-style code labels.
- [ ] Method summaries are meaningful, not all identical.
- [ ] Candidate method taxonomy gives family-specific learning advice.

## Gap And Idea QA

- [ ] No `G01/G02/I01/I02` visible labels.
- [ ] Research gaps use natural-language titles.
- [ ] Ranked ideas use natural-language titles.
- [ ] Supporting papers use full paper titles and links.
- [ ] Minimum experiment suggestions are short and high-level.
- [ ] Gap claims are not overclaimed.
- [ ] Dataset distillation / dataset condensation / synthetic dataset generation / coreset construction remain excluded unless explicitly requested.

## Source And Code QA

- [ ] arXiv records are preprint/background unless independently verified.
- [ ] DBLP is metadata-only unless official proceedings evidence exists.
- [ ] OpenReview acceptance status is explicit where used.
- [ ] CVF records are clear CVPR/ICCV/ECCV main proceedings pages.
- [ ] Code labels are human-readable.
- [ ] No reproducibility claim is made unless code was actually run.
- [ ] No fabricated papers, links, repositories, figures, captions, datasets, metrics, formulas, limitations, or results.

## Git Hygiene

- [ ] `examples/demo_outputs/` unchanged unless explicitly updating demos.
- [ ] `research_runs/` remains ignored/unpublished.
- [ ] No PPTX/PDF/figure files staged.
- [ ] No private/temp/cache/env/key files staged.

## Final Readiness Label

Choose one:

- [ ] final-ready for personal learning;
- [ ] usable with caveats;
- [ ] needs manual source/PDF review.
