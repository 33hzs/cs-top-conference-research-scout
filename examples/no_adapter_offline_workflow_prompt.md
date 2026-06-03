# Example Prompt: No-Adapter Offline Workflow

## Purpose

Use this when network access is unavailable or the user wants a fully local workflow over supplied paper records.

## When To Use

- You have manually collected paper metadata.
- You want no live source calls.
- You want scoring, clustering, gap analysis, idea ranking, report generation, and PPT outline generation.

## Prompt Text

```text
Use cs-top-conference-research-scout in offline mode.

Do not call live adapters.
Do not run browser searches.
Do not generate PPTX.

Input files:
- candidate papers: [path]
- optional gaps: [path]
- optional idea seeds: [path]

Workflow:
1. Validate records locally if possible.
2. Normalize candidate paper records.
3. Score and tier papers.
4. Build paper clusters.
5. Build or refine the Gap Evidence Matrix.
6. Generate 0-3 idea seeds per paper; do not force ideas.
7. Merge, deduplicate, score, and rank final ideas.
8. Export a Markdown report.
9. Build a Markdown PPT outline.

Preserve all provenance and uncertainty fields. Mark missing source verification clearly.
```

## Expected Output

A fully local research-scouting workflow using supplied records only.

## Safety / Verification Cautions

Offline mode can structure and score records, but it cannot independently verify source claims unless the needed source evidence is already included.

