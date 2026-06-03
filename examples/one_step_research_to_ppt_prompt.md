# Example Prompt: One-Step Research-to-PPT

These prompts demonstrate one-step use for the whole skill repository. They are prompt examples, not controlled demo outputs. Do not move user research runs into `examples/demo_outputs/` unless they are explicitly prepared, audited, and approved as generic repository demos.

## Generic Template

### Minimal Prompt

```text
Use cs-top-conference-research-scout to scout [TOPIC]. Produce candidate papers, core papers if enough verified papers exist, research gaps, ranked ideas, a Markdown report, and a supervisor-meeting PPT outline. Preserve provenance and uncertainty.
```

### Detailed Prompt

```text
Use cs-top-conference-research-scout to scout [TOPIC] from [VENUES] during [YEARS].

Find candidate papers, select at least 10 core papers if enough verified papers exist, build paper clusters, build a Gap Evidence Matrix, generate and rank research ideas, create a final Markdown report, and generate a supervisor-meeting PPT outline.

Generate PPTX only if supported and explicitly approved.
Preserve source provenance and uncertainty.
Do not fabricate papers, links, datasets, code repositories, metrics, or results.
If fewer than 10 verified highly relevant papers exist, explain the shortage and use verified direct plus adjacent/foundational papers instead.
```

## Model KD Example

```text
Use cs-top-conference-research-scout in one-step research-to-PPT mode.

Topic: model knowledge distillation for efficient large language models and multimodal models
Keywords: distillation, compression, teacher-student, instruction tuning, multimodal distillation, efficient inference
Venue scope: ACL, EMNLP, NAACL, NeurIPS, ICLR, ICML, CVPR, ICCV, ECCV
Time window: 2021-2026
Output: candidate papers, at least 10 core papers if enough verified papers exist, paper clusters, Gap Evidence Matrix, 3-5 ranked ideas, Markdown report, and supervisor-meeting PPT outline.
PPTX: only if supported and approved.

Do not treat arXiv-only papers as accepted top-conference papers.
Preserve provenance and uncertainty.
If the evidence is insufficient for 10 direct core papers, report the shortage and include verified adjacent/foundational anchors.
```

## RAG Reliability Example

```text
Use cs-top-conference-research-scout in one-step research-to-PPT mode.

Topic: RAG evaluation and retrieval-augmented generation reliability
Venue scope: SIGIR, ACL, EMNLP, NAACL, WWW / The Web Conference, KDD, ICLR, NeurIPS
Time window: 2021-2026
Include arXiv: supplementary only
Output preference: Markdown report plus supervisor-meeting PPT outline; no PPTX unless supported and explicitly approved.

Separate direct RAG evaluation/reliability papers from benchmark anchors, retrieval-only background, Findings/demo/applied-track records, and arXiv-only preprints.
Do not overstate benchmark-only ideas.
```

## Medical Image Classification Example

```text
Use cs-top-conference-research-scout in one-step research-to-PPT mode.

Topic: lightweight Vision Transformers for medical image classification under limited data or cross-dataset generalization
Venue scope: MICCAI, CVPR, ICCV, ECCV, NeurIPS, ICLR, ICML
Time window: 2021-2026
Keywords: lightweight ViT, medical image classification, limited data, domain shift, cross-dataset generalization
Compute constraints: single lab GPU preferred
Output preference: Markdown report plus supervisor-meeting PPT outline.

Prioritize verified direct papers, preserve arXiv-only papers as supplementary, and avoid forcing weak ideas if the literature is already too complete or hard to extend.
```
