# Controlled Demo Outputs

This directory contains controlled real demo outputs for `cs-top-conference-research-scout` v0.2.0 pre-release.

These demos are workflow examples, not publication-ready literature reviews. They demonstrate how the skill handles search planning, source-prioritized verification, candidate paper screening, paper-type separation, gap evidence analysis, idea ranking, and supervisor-meeting PPT outline generation.

Important caveats:

- The demos are not exhaustive literature reviews.
- Full PDF-level reading is still required before academic use.
- Code repositories and datasets were not deeply inspected unless explicitly stated.
- The audit notes must be read together with the demo reports.
- No PPTX files were generated.
- All research claims should be re-verified against official sources before use in a thesis, manuscript, grant proposal, or supervisor decision.

## Demos

- `medical_image_classification_demo/`: Lightweight Vision Transformers for medical image classification under limited data or cross-dataset generalization.
- `rag_reliability_demo/`: RAG evaluation and retrieval-augmented generation reliability.

## Current Audit Status

| Demo | Status | Key caveat |
|---|---|---|
| Medical image classification | Keep after revision | Direct core papers were revised to 7 direct/low-label core papers plus foundational/adjacent anchors. |
| RAG reliability | Keep after revision | Direct core papers were revised to 13, with CRAG and ClashEval labeled as NeurIPS Datasets and Benchmarks benchmark/core anchors. |
