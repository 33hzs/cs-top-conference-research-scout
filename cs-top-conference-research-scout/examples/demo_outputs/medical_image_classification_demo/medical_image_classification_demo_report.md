# Demo Research Scout Report: Lightweight Vision Transformers for Medical Image Classification

Demo date: 2026-06-02  
Skill: `cs-top-conference-research-scout`  
Scope: MICCAI, CVPR, ICCV, ECCV, NeurIPS, ICLR, ICML, 2021-2026  
Depth: standard review + idea-mining  
PPTX: not generated  
Publication status: this is a controlled demo report, not publication-ready.

## 1. Research Plan and Assumptions

Goal: identify evidence-backed research opportunities around lightweight Vision Transformers for medical image classification under limited data or cross-dataset generalization.

Assumptions:

- Main-conference papers are preferred.
- arXiv-only papers are not treated as accepted papers.
- Workshop papers are not treated as main-conference papers.
- Papers outside the exact topic can be included only as background or peripheral support.
- Direct medical-classification transformer papers are relatively sparse; the candidate pool therefore mixes direct medical classification, adjacent few-shot/OOD/VLM/federated medical classification, and foundational efficient/limited-data ViT papers.
- No 2026 accepted papers in the requested venues were verified during this run.

Execution plan:

1. Search official proceedings and trusted sources first.
2. Build a candidate pool with provenance and verification labels.
3. Screen and tier candidates by relevance, venue/type, reproducibility, and idea potential.
4. Select direct core papers and separate background/adjacent anchors.
5. Cluster papers by task/method/data/evaluation.
6. Build a gap evidence matrix.
7. Generate paper-level idea seeds, allowing zero ideas where appropriate.
8. Merge/rank 3-5 final ideas.
9. Draft a supervisor-meeting slide outline.

## 2. Search Queries and Source Strategy

Primary source order used:

1. Official proceedings and conference pages: MICCAI Open Access, CVF Open Access, CVPR virtual, ECVA, OpenReview, PMLR.
2. DBLP for venue/title verification.
3. Papers with Code and verified project pages for code clues.
4. Search snippets only as discovery aids, not as final acceptance proof.

Representative queries:

- `MICCAI 2024 "Med-Former" medical image classification`
- `MICCAI 2023 "Transformer-based end-to-end classification of variable-length volumetric data"`
- `MICCAI 2023 "FeSViBS" Vision Transformer`
- `CVPR 2022 "M3T" medical image classifier transformer`
- `CVPR 2023 PEFAT semi-supervised medical image classification`
- `MICCAI 2024 "Few-shot Adaptation of Medical Vision-Language Models"`
- `MICCAI 2025 "Weighted Stratification" multi-label medical image classification`
- `ICLR 2022 MobileViT OpenReview`
- `NeurIPS 2022 EfficientFormer OpenReview`
- `ECCV 2022 "Training Vision Transformers with Only 2040 Images"`

Key verified sources include:

- MICCAI 2024 Open Access index: https://papers.miccai.org/miccai-2024/
- MICCAI 2025 Open Access paper pages: https://papers.miccai.org/miccai-2025/
- MICCAI 2023 accepted-paper pages: https://conferences.miccai.org/2023/papers/
- CVF Open Access for CVPR/ICCV: https://openaccess.thecvf.com/
- OpenReview for ICLR/NeurIPS papers: https://openreview.net/
- PMLR for ICML: https://proceedings.mlr.press/
- ECVA for ECCV: https://www.ecva.net/
- DBLP records for cross-checking selected papers.

## 3. Candidate Paper Pool

Full candidate table saved as:

- `examples/demo_outputs/medical_image_classification_candidate_papers.md`

Summary:

- Total candidates: 38.
- Direct/low-label core medical evidence after audit: 7 papers.
- Strong adjacent VLM/OOD/federated candidates: 11.
- Peripheral medical transformer or classification-adjacent papers: 8.
- Foundational/background efficient or limited-data ViT papers: 8.
- Excluded: 1 unaccepted/unverified submission.

The pool did not reach 50 because the reliable, source-verifiable set within the requested venues is narrower than the broad topic phrasing suggests. I stopped rather than filling the table with weak or unverifiable papers.

## 4. Candidate Tiering

Core:

- P01 M3T, CVPR 2022
- P02 Med-Former, MICCAI 2024
- P04 Transformer-Based End-to-End Classification of Variable-Length Volumetric Data, MICCAI 2023
- P05 TransLiver, MICCAI 2023
- P08 FeSViBS, MICCAI 2023
- P13 PEFAT, CVPR 2023
- P25 Weighted Stratification in Multi-Label Contrastive Learning, MICCAI 2025

Strong Candidate:

- P06 Transformer Based Multi-View Network for Mammographic Image Classification
- P07 RemixFormer
- P09 CXR-CLIP
- P10 M-FLAG
- P11 MedKLIP
- P14 Few-shot Adaptation of Medical Vision-Language Models
- P15 Mammo-CLIP
- P16 CP-CLIP
- P18 Adapting VLMs for Generalizable Anomaly Detection
- P19 FACMIC
- P23 Geometry-Guided Local Alignment for Multi-View VLP in Mammography
- P24 Hierarchical Vision-Language Learning for Medical OOD Detection
- P26 Global and Local Vision-Language Alignment

Peripheral:

- P12 LIMITR
- P17 Anatomical Structure-Guided Medical VLP
- P20 FedMLP
- P21 BiasPruner
- P22 Confidence Matters
- P27 ViTAL-CT
- P28 TransNuSeg
- P29 TransFuse

Background / Foundational:

- P30 ViT
- P31 DeiT
- P03 Training Vision Transformers with Only 2040 Images
- P32 Swin Transformer
- P33 CvT
- P34 MAE
- P35 MobileViT
- P36 EfficientFormer
- P37 SwinV2

Too Complete / Hard to Extend:

- P14 Few-shot Adaptation of Medical VLMs: strong benchmark; a direct "do another benchmark" idea is weak unless the project adds a distinct lightweight/cross-dataset axis.
- P15 Mammo-CLIP / P23 geometry-guided mammography VLP: strong domain-specific line; extension requires mammography data and careful baseline control.
- P37 SwinV2: foundational and compute-heavy; useful baseline/backbone, not a feasible small thesis extension by itself.

Excluded:

- P38 "Should We Replace CNNs with Transformers for Medical Images?": excluded from accepted top-conference evidence because accepted venue status was not verified in this run.

## 5. Revised Core Papers and Anchors With Verification Status

Post-audit note: the first demo originally described "10 core papers." A stricter audit finds 7 direct or low-label core papers, plus several verified background or adjacent anchors. P03 is foundational but not medical; P15 and P24 are verified adjacent VLM/OOD papers rather than direct lightweight medical-classification core.

| ID | Paper | Audit role | Verification |
|---|---|---|---|
| P01 | M3T | Direct Core | Verified by DBLP and CVF/PWC. |
| P02 | Med-Former | Direct Core | Verified by MICCAI 2024 OA index and DBLP. |
| P04 | Variable-Length Volumetric Transformer | Direct Core | Verified by MICCAI OA and DBLP. |
| P05 | TransLiver | Direct Core | Verified by MICCAI OA; code upgraded to verified after audit. |
| P08 | FeSViBS | Direct Core | Verified by MICCAI OA and program; code title matched. |
| P13 | PEFAT | Low-label Core Support | Verified by CVPR virtual and CVF. |
| P25 | Weighted Stratification Multi-Label Contrastive Learning | Low-label / Long-tail Core Support | Verified by MICCAI OA. |
| P03 | Training ViTs with Only 2040 Images | Background / Foundational | Verified by ECVA; not medical. |
| P15 | Mammo-CLIP | Strong Adjacent / Too Complete | Verified by MICCAI OA and project page; VLM/mammography-specific. |
| P24 | Hierarchical VLM for Medical OOD | Strong Adjacent | Verified by MICCAI OA and DBLP; OOD/VLM rather than supervised classification. |

## 6. Paper Cluster Matrix

| Cluster | Papers | Task | Method family | Datasets / setting | Main limitation for idea-mining |
|---|---|---|---|---|---|
| C1 Direct medical transformer classifiers | P01, P02, P04, P05, P06, P07 | 3D MRI/OCT/liver/mammography classification | ViT/hybrid transformer aggregation | ADNI/AIBL/OASIS, OCT, liver CT, mammography | Heterogeneous modalities and limited code make fair comparison hard. |
| C2 Low-label/semi-supervised medical classification | P03, P13, P14, P25, P31 | Limited labels, few-shot, long-tail | Distillation, pseudo-labeling, contrastive learning | General small data, medical classification benchmarks, CXR | The evidence is split between general ViTs and medical non-ViT baselines. |
| C3 VLM/foundation transfer and OOD | P09, P10, P11, P14, P15, P16, P18, P23, P24, P26 | Few-shot, zero-shot, OOD, robustness | CLIP/VLM, local/global alignment | CXR, mammography, multi-modal medical datasets | Strong but often not lightweight at inference; distillation remains an open practical angle. |
| C4 Federated/domain-shifted classification | P08, P19, P20, P21 | Center/task heterogeneity and privacy | FL, split learning, CLIP/federated classification | FedISIC/HAM/skin, multi-label medical classification | Systems complexity and communication overhead may dominate model novelty. |
| C5 Efficient/foundational ViT backbones | P30, P31, P32, P33, P34, P35, P36, P37 | General image classification/backbone design | ViT, DeiT, Swin, CvT, MAE, MobileViT, EfficientFormer | ImageNet/general vision | Need medical validation; cannot assume ImageNet efficiency transfers to low-label medical domains. |

## 7. Gap Evidence Matrix

Full matrix saved as:

- `examples/demo_outputs/medical_image_classification_gap_evidence_matrix.md`

Top gaps:

1. Limited-label and cross-dataset generalization are studied, but rarely together for lightweight medical ViT classifiers.
2. Medical-specific transformer classification papers have uneven code and reproducibility signals.
3. Multi-view/volumetric medical transformers need lightweight evaluation under missing slices/views/phases.
4. VLM/foundation approaches improve few-shot/OOD transfer, but lightweight supervised transformer distillation remains under-tested.
5. Long-tail CXR classification is not yet integrated cleanly with lightweight ViT adaptation.
6. Several strong papers are too complete or too domain-specific to extend cheaply.

## 8. Paper-Level Idea Seeds

Full idea seed and ranking file saved as:

- `examples/demo_outputs/medical_image_classification_ideas.md`

Important behavior in this demo:

- P14 generates no direct extension idea because it is already a strong benchmark.
- P30/P34/P37 are rejected as direct idea sources because they are broad foundational papers.
- Several seeds are merged rather than treated as separate ideas.

## 9. Merged and Ranked Final Ideas

| Rank | Idea | Score | Recommendation |
|---:|---|---:|---|
| 1 | Cross-dataset low-label benchmark for lightweight medical ViT classifiers | 82 | Best feasibility/evidence balance, but novelty must be protocol plus compact adaptation rather than a guaranteed model contribution. |
| 2 | Slice-efficient transformer aggregation for variable-length 3D classification under dataset shift | 72 | Promising if data are available; volumetric data access and compute remain real risks. |
| 3 | VLM-to-lightweight classifier distillation for few-shot medical classification | 70 | Promising but speculative because VLM baselines and domain-specific weights may be heavy. |
| 4 | Long-tail contrastive lightweight ViT for multi-label chest X-ray classification | 68 | Narrow thesis angle; P25 is already strong, so novelty must be in lightweight/low-label analysis. |
| 5 | Federated block-sampled lightweight ViT for center-shifted skin or retinal classification | 60 | Backup/defer because systems complexity is high. |

## 10. Minimum Viable Experiment Plan for Top Idea

Top idea: cross-dataset low-label benchmark for lightweight medical ViT classifiers.

First experiment:

1. Choose one 2D modality first: skin lesion or chest X-ray.
2. Use public data where possible:
   - Skin: HAM10000 / ISIC variants.
   - CXR: NIH ChestXRay14; CheXpert or MIMIC-CXR only if access is available.
   - Quick sanity subset: MedMNIST for pipeline validation, not final evidence.
3. Create 1%, 5%, and 10% labeled splits.
4. Compare:
   - CNN baselines: ResNet/DenseNet.
   - Transformers: ViT-tiny, Swin-tiny, CvT, MobileViT, EfficientFormer.
   - One label-efficient recipe: DeiT-style distillation or PEFAT-style semi-supervised selection.
5. Evaluate same-dataset and cross-dataset transfer.

Primary metrics:

- AUC or AUROC where appropriate.
- Balanced accuracy.
- Macro-F1.
- Calibration: ECE or Brier score.
- Compute: parameter count, FLOPs, training time, inference time, memory.

Validation result:

- Continue only if at least one lightweight transformer or label-efficient recipe improves robustness/calibration or compute-normalized performance over CNN baselines under low labels.

Kill criteria:

- Stop model-design work if CNN baselines dominate under all low-label and cross-dataset tests, or if transformer results require disproportionate compute/tuning.

Possible negative-result value:

- A rigorous negative benchmark showing when lightweight ViTs do not help under medical data scarcity could still be useful if the protocol is clean and reproducible.

## 11. Risk Analysis and Kill Criteria

| Risk | Severity | Mitigation |
|---|---|---|
| Dataset access, especially MIMIC-CXR/ADNI | Medium-high | Start with public/easy datasets; treat restricted datasets as phase 2. |
| Label-space mismatch across datasets | High | Choose one modality with compatible labels first; document mapping rules. |
| Transformer baselines unstable in low labels | Medium | Use repeated splits, fixed compute budgets, and CNN baselines. |
| Novelty too benchmark-like | Medium | Frame contribution as a reproducible evidence study plus compact adaptation recipe. |
| Code availability uneven | Medium | Start from verified-code papers and standard backbones. |
| Medical VLM baselines too heavy | Medium-high | Keep VLM distillation as idea 3, not top idea. |

Global kill criteria:

- No reproducible advantage over CNN baselines.
- No clean cross-dataset label mapping.
- Compute budget exceeds workstation-scale training.
- The result becomes only a backbone leaderboard with no evidence-driven insight.

## 12. Fifteen-Slide Supervisor-Meeting PPT Outline

1. Topic and goal: lightweight ViTs for medical classification under low data and dataset shift.
2. Executive summary: the best idea is a controlled cross-dataset low-label benchmark plus compact adaptation recipe.
3. Motivation: medical labels are scarce and deployment data shifts across centers/devices.
4. Search scope: MICCAI/CVPR/ICCV/ECCV/NeurIPS/ICLR/ICML, 2021-2026, official sources first.
5. Literature taxonomy: direct classifiers, low-label methods, VLM/OOD, federated/domain-shift, efficient ViT backbones.
6. Core paper clusters: show C1-C5 cluster matrix.
7. Representative top papers: direct core P01, P02, P04, P05, P08, P13, P25; adjacent anchors P14, P15, P24.
8. Candidate ranking and code availability: verified code, code-unverified, and reproducibility-caution papers.
9. Gap Evidence Matrix: G1-G6, with verified support separated from weak/uncertain support.
10. Idea 1: cross-dataset low-label benchmark for lightweight ViTs.
11. Idea 2: slice-efficient variable-length 3D transformer aggregation.
12. Idea 3: VLM-to-lightweight classifier distillation.
13. Idea comparison: evidence, feasibility, data, compute, publication risk.
14. Minimum viable experiment: dataset, baselines, metrics, timeline, validation result.
15. Risks, kill criteria, next steps, and source links.

Backup slides:

- Full candidate table.
- Core paper cards for P01, P02, P04, P05, P08, P13, P25.
- Adjacent benchmark cards for P14, P15, P19, P24.
- Full gap evidence matrix.
- Dataset mapping plan.
- Code availability table.
- Excluded/uncertain paper table.
- Extended references.

## 13. Verification Checklist

- [x] No PPTX generated.
- [x] arXiv-only papers are not treated as accepted conference papers.
- [x] Workshop papers are not treated as main-conference papers.
- [x] Candidate pool preserves source provenance.
- [x] Code links are marked verified only when source/project page matched the paper; otherwise unverified.
- [x] Unverified/partially verified papers are not used as the strongest evidence.
- [x] Too-complete papers are not forced into weak ideas.
- [x] Paper-level idea seeds allow zero ideas.
- [x] Major claims in this report are tied to listed source URLs.
- [ ] Not publication-ready; requires manual PDF reading, full paper-card extraction, and source re-verification before academic use.
- [ ] Post-audit revisions were applied to the demo tables; keep the audit note with the demo if published as an example.

## 14. What Could Not Be Fully Verified

- Several MICCAI 2022 and 2024 category-index items were discovered, but not all detail pages were opened in this run.
- Some code links listed on project pages were not independently inspected at repository README level.
- Citation counts were intentionally not used.
- 2026 accepted papers in the requested venues were not verified.
- This run did not perform full PDF-level extraction for every candidate.

## 15. References and Source Links

Selected source links:

- M3T DBLP: https://dblp.org/rec/conf/cvpr/JangH22
- M3T CVF: https://openaccess.thecvf.com/content/CVPR2022/html/Jang_M3T_Three-Dimensional_Medical_Image_Classifier_Using_Multi-Plane_and_Multi-Slice_Transformer_CVPR_2022_paper.html
- MICCAI 2024 Open Access: https://papers.miccai.org/miccai-2024/
- Med-Former DBLP: https://dblp.org/rec/conf/miccai/ChowdaryY24
- ECCV 2022 Training ViTs with Only 2040 Images: https://www.ecva.net/papers/eccv_2022/papers_ECCV/html/5381_ECCV_2022_paper.php
- Variable-length volumetric classification MICCAI page: https://conferences.miccai.org/2023/papers/669-Paper2405.html
- TransLiver MICCAI page: https://conferences.miccai.org/2023/papers/671-Paper1235.html
- FeSViBS MICCAI page: https://conferences.miccai.org/2023/papers/270-Paper1257.html
- FeSViBS GitHub: https://github.com/faresmalik/FeSViBS
- PEFAT CVPR virtual: https://cvpr.thecvf.com/virtual/2023/poster/21228
- PEFAT CVF PDF: https://openaccess.thecvf.com/content/CVPR2023/papers/Zeng_PEFAT_Boosting_Semi-Supervised_Medical_Image_Classification_via_Pseudo-Loss_Estimation_and_CVPR_2023_paper.pdf
- Few-shot Medical VLMs MICCAI page: https://papers.miccai.org/miccai-2024/328-Paper2320.html
- Mammo-CLIP MICCAI page: https://papers.miccai.org/miccai-2024/488-Paper0926.html
- Mammo-CLIP project: https://shantanu-ai.github.io/projects/MICCAI-2024-Mammo-CLIP/
- MICCAI 2024 categories: https://papers.miccai.org/miccai-2024/categories/
- MICCAI 2024 program PDF: https://conferences.miccai.org/2024/files/downloads/MICCAI2024-Detailed-Oral-and-Poster-Program.pdf
- Hierarchical VLM OOD MICCAI page: https://papers.miccai.org/miccai-2025/0411-Paper0985.html
- Weighted Stratification MICCAI page: https://papers.miccai.org/miccai-2025/1019-Paper1834.html
- Geometry-guided mammography VLP MICCAI page: https://papers.miccai.org/miccai-2025/0374-Paper2415.html
- MICCAI 2025 categories: https://papers.miccai.org/miccai-2025/categories
- MICCAI 2025 program: https://conferences.miccai.org/2025/files/downloads/MICCAI2025-Main-Conference-Session-Assignment-For-Authors.pdf
- ViT OpenReview: https://openreview.net/forum?id=YicbFdNTTy
- DeiT PMLR: https://proceedings.mlr.press/v139/touvron21a
- Swin Transformer CVF: https://openaccess.thecvf.com/content/ICCV2021/html/Liu_Swin_Transformer_Hierarchical_Vision_Transformer_Using_Shifted_Windows_ICCV_2021_paper
- CvT CVF: https://openaccess.thecvf.com/content/ICCV2021/html/Wu_CvT_Introducing_Convolutions_to_Vision_Transformers_ICCV_2021_paper.html
- MAE CVF: https://openaccess.thecvf.com/content/CVPR2022/html/He_Masked_Autoencoders_Are_Scalable_Vision_Learners_CVPR_2022_paper.html
- MobileViT OpenReview: https://openreview.net/forum?id=vh-0sUt8HlG
- EfficientFormer OpenReview: https://openreview.net/forum?id=NXHXoYMLIG
- SwinV2 CVF: https://openaccess.thecvf.com/content/CVPR2022/html/Liu_Swin_Transformer_V2_Scaling_Up_Capacity_and_Resolution_CVPR_2022_paper.html
