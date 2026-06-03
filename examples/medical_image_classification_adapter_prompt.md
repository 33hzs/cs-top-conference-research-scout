# Example Prompt: Medical Image Classification With Adapter Help

## Purpose

Use this for a medical imaging topic where accepted-venue verification and arXiv/preprint separation matter.

## When To Use

- You are scouting lightweight vision models or Vision Transformers for medical image classification.
- You want MICCAI/CVF/OpenReview/DBLP provenance help.
- You need feasible ideas under limited data or cross-dataset generalization.

## Prompt Text

```text
Use cs-top-conference-research-scout for an adapter-assisted medical image classification scout.

Topic: Lightweight Vision Transformers for medical image classification under limited data or cross-dataset generalization
Venue scope: MICCAI, CVPR, ICCV, ECCV, NeurIPS, ICLR, ICML
Time window: 2021-2026
Depth: standard review + idea-mining
Include arXiv: yes, supplementary only
Prioritize code availability: yes, but do not call code reproducibility verified without inspection
Compute constraints: single lab GPU preferred
PPT: Markdown outline only; no PPTX

Use adapters only where appropriate:
- CVF for CVPR/ICCV/ECCV main proceedings context
- OpenReview for explicit ICLR/NeurIPS/ICML acceptance status
- DBLP for metadata/partial verification
- arXiv for preprint support only

Output:
1. Research plan and assumptions
2. Source strategy
3. Candidate paper table with provenance
4. Core/anchor/strong/peripheral tiering
5. Cluster matrix
6. Gap Evidence Matrix
7. Idea seeds and final idea ranking
8. Minimum viable experiment plan
9. Markdown PPT outline
10. Verification checklist
```

## Expected Output

A cautious literature-to-idea report focused on feasible medical-image classification experiments.

## Safety / Verification Cautions

Do not treat arXiv-only papers as accepted. Do not infer cross-dataset generalization unless the paper actually evaluates it or clearly states the limitation.

