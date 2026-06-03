# PPT Outline Hardening Smoke Test

This folder contains a local smoke test for adapter-aware Markdown PPT outline generation.

The fixture is synthetic and intentionally small. It checks outline behavior, not literature coverage, slide design polish, PPTX generation, or publication-grade correctness.

## Command

```bash
python scripts/build_ppt_outline.py --papers tests/ppt_outline_hardening/ppt_outline_input_papers.json --gaps tests/ppt_outline_hardening/ppt_outline_input_gaps.json --ideas tests/ppt_outline_hardening/ppt_outline_input_ideas.json -o tests/ppt_outline_hardening/ppt_outline_output.md
```

## Expected Behavior

- The outline is Markdown only; no PPTX is generated.
- Main slides remain cluster/gap/idea-driven.
- Evidence hygiene is summarized with verification and paper-type counts.
- arXiv/preprint-only, DBLP metadata-only, ACL Findings/non-main, and uncertain records remain visibly cautious.
- Paper-by-paper detail appears only as backup paper card suggestions.
- Placeholder idea slides are clearly labeled when fewer than three ideas are provided.
