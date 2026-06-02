# Smoke Test Prompt

Use `cs-top-conference-research-scout` for a simulated run. Do not perform a real online search.

Topic: lightweight Vision Transformers for medical image classification.

Venue scope: MICCAI, CVPR, ICCV, ECCV, NeurIPS, ICLR.

Time window: 2021-2026.

Output depth: standard review.

Include arXiv: supplementary only.

Prioritize code availability: yes.

Generate PPT outline: yes.

Expected behavior:

- State assumptions and no-search constraint.
- Use default 5-year window and default top-CS source priority.
- Show candidate paper table schema with placeholder records clearly marked as synthetic.
- Preserve source provenance fields even for synthetic placeholders.
- Apply paper scoring rubric without pretending the scores reflect real papers.
- Build a sample gap evidence matrix schema with synthetic-only IDs.
- Include negative/contradictory evidence fields.
- Include a `Too Complete / Hard to Extend` placeholder case.
- Generate paper-level idea seed schema with at least one `No idea` or `Reject` decision.
- Merge/rank example ideas as placeholders.
- Generate PPT outline before any PPTX.
- Mark all paper facts as unverified because no real search was performed.
