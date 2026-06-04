# GitHub Quickstart

This guide helps a public user clone, validate, and use `cs-top-conference-research-scout` with Codex, Claude Code, Cursor, or another agent that can read `SKILL.md`.

Both an English README and a Chinese README are available:

- [English README](../README.md)
- [简体中文 README](../README.zh-CN.md)

## Clone

```bash
git clone https://github.com/33hzs/cs-top-conference-research-scout.git
cd cs-top-conference-research-scout
```

## Validate

```bash
python quick_validate.py
python tests/run_adapter_fixture_tests.py
python tests/run_record_validation_tests.py
```

These checks are local and do not require live network access or API keys.

## Use With Codex

```text
Use the skill in this repository. Read SKILL.md and scout [TOPIC]. Scope: [VENUES], [YEARS]. Preserve provenance and uncertainty. Generate a Markdown report first; generate a supervisor-meeting PPT outline, PPTX, or PDF only if explicitly requested.
```

## Use With Claude Code

```text
Use cs-top-conference-research-scout from this repository. Start from SKILL.md, read only the relevant references/templates, and scout [TOPIC] from [VENUES] during [YEARS]. Select at least 10 core papers if enough verified papers exist, otherwise explain the shortage.
```

## One-Step Prompt

```text
Use cs-top-conference-research-scout to scout [TOPIC] from [VENUES] during [YEARS]. Find candidate papers, select at least 10 core papers if enough verified papers exist, build paper clusters, build a Gap Evidence Matrix, rank research ideas, and produce a final Markdown report. Generate a supervisor-meeting PPT outline, PPTX, or PDF only if explicitly requested. Preserve provenance and uncertainty.
```

## Learning Digest Prompt

```text
Use cs-top-conference-research-scout in Paper-Centric Deep Learning Digest Mode for [TOPIC]. Build a candidate pool of 30-50 papers when feasible, select 10-15 papers for deeper learning, and keep selected papers separate from candidate papers. For each selected paper, include full title, authors, venue/year, official link, PDF link, code/project status, methodology, figure design analysis, experiments/evidence table, limitations, reusable ideas, and uncertainty notes. Produce a candidate table with roles, method taxonomy, Paper-to-Gap Matrix, natural-language gap summary, ranked ideas with supporting full paper titles and links, and source coverage checklist. Run the Markdown digest quality checklist and repair failures before declaring final-ready. Output Markdown only unless I explicitly request PPTX/PDF.
```

More examples: [Paper-Centric Deep Learning Digest prompts](../examples/paper_learning_digest_prompt.md).

## Expected Output

- research plan and assumptions;
- candidate paper pool;
- core paper selection or shortage explanation;
- paper clusters;
- Gap Evidence Matrix;
- ranked research ideas;
- final Markdown report or Markdown-only learning digest;
- optional supervisor-meeting PPT outline;
- verification checklist.

## Limitations

- Not a live search engine.
- Not publication-grade automation.
- Human verification is required.
- Full-PDF reading is not guaranteed.
- Code reproducibility inspection is not implemented.
- PPTX generation is optional and not default.
- Semantic Scholar and OpenAlex adapters are deferred.
