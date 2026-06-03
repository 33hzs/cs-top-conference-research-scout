# Example Prompt: Paper-Centric Learning Digest

Use these prompts when the goal is to learn a research direction paper by paper. These are prompt examples, not controlled demo outputs.

## Generic Template

```text
Use cs-top-conference-research-scout in Paper-Centric Learning Digest Mode.

Topic: [research direction]
Venue scope: [venues]
Time window: [years]
Learning goal: understand methodology, main figures, method taxonomy, gaps, and idea inspiration
Output preference: Markdown learning digest plus learning-oriented PPT outline

For each core paper, provide:
- title, link, venue/year, and verification status
- method in 1-2 sentences
- methodology details
- main figure design and whether the official PDF/figure was inspected
- experiments and datasets
- limitations
- reusable ideas
- related gaps

Also produce:
- method taxonomy table
- paper-to-gap matrix
- Gap Evidence Matrix
- ranked ideas with supporting paper names and links

Do not fabricate papers, figures, methods, links, datasets, metrics, or results. Mark main figure analysis as not inspected if the official PDF or figure was not read.
```

## Model KD Example

```text
Use cs-top-conference-research-scout in Paper-Centric Learning Digest Mode.

Topic: model knowledge distillation for efficient large language models and multimodal models
Keywords: distillation, compression, teacher-student, instruction tuning, multimodal distillation, efficient inference
Venue scope: ACL, EMNLP, NAACL, NeurIPS, ICLR, ICML, CVPR, ICCV, ECCV
Time window: 2021-2026
Learning goal: understand method families, main pipeline figures, reusable distillation design patterns, and paper-to-gap mapping

Produce a paper-by-paper learning digest, method taxonomy table, paper-to-gap matrix, Gap Evidence Matrix, ranked ideas with paper names and links, and a learning-oriented PPT outline.
```

## Medical Imaging Example

```text
Use cs-top-conference-research-scout in Paper-Centric Learning Digest Mode.

Topic: lightweight Vision Transformers for medical image classification under limited data or cross-dataset generalization
Venue scope: MICCAI, CVPR, ICCV, ECCV, NeurIPS, ICLR, ICML
Time window: 2021-2026
Learning goal: understand model design, data regime, main figures, evaluation setups, generalization gaps, and feasible idea inspiration

For each core paper, explain the methodology and main figure design. Mark figure analysis as not inspected if the official PDF or figure was not read.
```

## RAG Example

```text
Use cs-top-conference-research-scout in Paper-Centric Learning Digest Mode.

Topic: RAG evaluation and retrieval-augmented generation reliability
Venue scope: SIGIR, ACL, EMNLP, NAACL, WWW, KDD, ICLR, NeurIPS
Time window: 2021-2026
Learning goal: understand benchmark design, evaluation methodology, reliability failure modes, paper-to-gap mapping, and idea inspiration

Separate direct RAG reliability papers from benchmark anchors, retrieval-only background, Findings/demo records, and arXiv-only preprints. Preserve source links and uncertainty.
```

