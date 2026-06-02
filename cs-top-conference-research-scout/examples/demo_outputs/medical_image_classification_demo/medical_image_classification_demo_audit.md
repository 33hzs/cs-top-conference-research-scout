# Audit: Medical Image Classification Demo Output

Audit date: 2026-06-02  
Audited files:

- `medical_image_classification_demo_report.md`
- `medical_image_classification_candidate_papers.md`
- `medical_image_classification_gap_evidence_matrix.md`
- `medical_image_classification_ideas.md`

## Audit Summary

Recommendation: **keep after revision**.

The demo is useful as an example of the skill's workflow, but it should not be kept as-is. The overall idea-mining direction is reasonable, and many core venue/status checks are valid. However, the first report overstates the candidate pool in a few places:

- The "10 core papers" claim is too generous. Several listed core papers are better treated as background or strong adjacent evidence rather than primary core medical-classification evidence.
- Some Strong Candidate papers were only partially verified in the original report; a few can now be upgraded after audit, while others should remain weak support.
- Code verification was conservative for some papers but incorrect for TransLiver, CXR-CLIP, and FACMIC, which have official or matching code evidence.
- Some gaps rely on mixed direct and adjacent evidence. They remain meaningful, but G2, G3, G4, and G5 should explicitly separate verified/direct support from weak or peripheral support.
- Idea I1 remains the strongest, but should be framed as a reproducible benchmark plus compact adaptation study, not as a guaranteed novel method paper.

The demo should be kept only after adding an audit note or revising the original report to reflect the downgrades below.

## Paper Verification Audit

### Core Papers

| ID | Original status | Audit status | Accepted venue proof | Audit action |
|---|---|---|---|---|
| P01 M3T | Core | Verified Core | CVF page states CVPR 2022 proceedings and says CVF versions are identical to accepted versions; DBLP also lists CVPR 2022. | Keep as Core. |
| P02 Med-Former | Core | Verified Core | DBLP lists MICCAI 2024 Part XI, pages 448-457; MICCAI 2024 OA index lists the paper. | Keep as Core, but code remains unverified. |
| P03 Training ViTs with Only 2040 Images | Core / Background | Verified Background / Foundational | ECVA page verifies ECCV 2022. | Downgrade from Core to Background because it is not medical. Use as mechanism evidence only. |
| P04 Variable-Length Volumetric Classification | Core | Verified Core | MICCAI 2023 accepted-paper page lists title, authors, DOI, code, datasets. | Keep as Core. |
| P05 TransLiver | Core | Verified Core | MICCAI 2023 accepted-paper page lists title, DOI, and reviews. | Keep as Core; update code to verified. |
| P08 FeSViBS | Core | Verified Core | MICCAI 2023 accepted-paper page and main-conference program list the title. | Keep as Core. |
| P13 PEFAT | Core | Verified Core | CVPR virtual page and CVF PDF verify CVPR 2023. | Keep as Core for limited-label medical classification, but note it is not ViT-specific. |
| P15 Mammo-CLIP | Core | Verified Strong / Too Complete | MICCAI 2024 OA page verifies acceptance and code link. | Downgrade from Core to Strong / Too Complete because it is VLM/mammography-specific and not lightweight ViT. |
| P24 Hierarchical VLM OOD | Core | Verified Strong Candidate | MICCAI 2025 OA page verifies acceptance and code link. | Downgrade from Core to Strong Candidate because it is OOD/VLM, not supervised medical classification. |
| P25 Weighted Stratification | Core | Verified Core | MICCAI 2025 OA page verifies acceptance, datasets, code, and BibTeX. | Keep as Core for long-tail/limited-label evidence; note not ViT-specific. |

Revised core set:

- Direct verified medical transformer/classification core: P01, P02, P04, P05, P08.
- Verified low-label medical classification support: P13, P25.
- Verified foundational/background support: P03, P31, P35, P36.
- Verified strong adjacent VLM/OOD support: P14, P15, P19, P24.

The revised report should say "7 direct or low-label core papers plus foundational/adjacent anchors" rather than "10 core papers" unless it defines core more broadly.

### Strong Candidate Papers

| ID | Original status | Audit status | Evidence | Audit action |
|---|---|---|---|---|
| P06 Multi-View Mammographic Transformer | Strong Candidate / partial | Verified Strong Candidate | DBLP lists MICCAI 2022; MICCAI 2022 program/list confirms title. | Upgrade venue verification; code remains unverified. |
| P07 RemixFormer | Strong Candidate / partial | Partially verified / title correction needed | MICCAI 2022 accepted list includes "RemixFormer: A Transformer Model for Precision Skin Tumor Differential Diagnosis via Multi-modal Imaging and Non-imaging Data". Original report's "missing modalities" wording is inaccurate. | Keep only as weak support until detail page is checked; correct title. |
| P09 CXR-CLIP | Strong Candidate | Verified Strong Candidate | MICCAI 2023 accepted-paper page lists DOI, datasets, and code. | Upgrade venue and code verification. |
| P10 M-FLAG | Strong Candidate | Partially verified | MICCAI 2023 program/search references exist, but official detail page was not opened in audit. | Do not use as primary gap evidence. |
| P11 MedKLIP | Strong Candidate | Verified Strong Candidate | CVF ICCV 2023 page verifies proceedings, title, authors, and claims classification/grounding evaluation. | Keep as verified adjacent VLP support. |
| P14 Few-shot Medical VLMs | Too Complete / Hard to Extend | Verified Strong / Too Complete | MICCAI 2024 OA page lists title, BibTeX, code, datasets; GitHub README matches title. | Keep as benchmark/reference, not idea seed. |
| P16 CP-CLIP | Strong Candidate | Verified Strong Candidate | MICCAI 2024 OA detail page verifies paper; code promised but no code link on page. | Keep as verified venue, code-unverified. |
| P18 Medical Anomaly VLM Adaptation | Strong Candidate | Verified Peripheral / Strong Adjacent | CVF CVPR 2024 page verifies accepted CVPR paper, but task is anomaly detection. | Use as adjacent OOD support only. |
| P19 FACMIC | Strong Candidate | Verified Strong Candidate with reproducibility caution | MICCAI 2024 OA page lists code; GitHub README says accepted at MICCAI 2024. Reviews mention code/run concerns. | Upgrade verification; keep reproducibility warning. |
| P23 Geometry-Guided Mammography VLP | Strong Candidate | Verified Strong Candidate | MICCAI 2025 OA page verifies title. | Keep; code remains unverified. |
| P26 Global/Local VLM Alignment | Strong Candidate | Partially verified | MICCAI 2025 PDF/program found; detail page not opened. | Keep as weak support only. |

## Code Verification Audit

| Paper | Original code status | Audited code status | Evidence |
|---|---|---|---|
| P04 VLFAT | Verified from MICCAI page | Verified | MICCAI page links `marziehoghbaie/VLFAT`; GitHub README says it contains source code for the accepted MICCAI 2023 paper. |
| P05 TransLiver | Code not found / unverified | Verified | MICCAI page links `sherrydoge/TransLiver`; GitHub README says "Code for MICCAI2023 paper: TransLiver..." |
| P08 FeSViBS | Verified | Verified | GitHub README says source code for the MICCAI 2023 paper. |
| P09 CXR-CLIP | Code unverified | Verified from MICCAI page | MICCAI 2023 page links `kakaobrain/cxr-clip`; repository mirror/search evidence also matches title. |
| P13 PEFAT | Verified | Verified | CVPR virtual page links code; GitHub README says CVPR2023 PEFAT. |
| P14 Few-shot MedVLMs | Verified | Verified | MICCAI page links GitHub; README states MICCAI 2024 few-shot adaptation implementation. |
| P15 Mammo-CLIP | Project page lists code, not independently checked | Verified | MICCAI page links `batmanlab/Mammo-CLIP`; GitHub README title matches paper. |
| P19 FACMIC | Code unverified | Verified with caution | MICCAI page links `AIPMLab/FACMIC`; GitHub README says accepted at MICCAI 2024. Reviews mention a code bug that authors say they fixed. |
| P24 HVL | Verified from MICCAI page | Verified from official page only | MICCAI 2025 page lists OpenI code link. Repository content was not deeply inspected. |
| P25 ws-MulSupCon | Verified | Verified | MICCAI page links GitHub; README says official implementation. |
| P32/P33/P35/P37 backbones | Verified or unverified mixed | Verified where official proceedings page or OpenReview links code | These should remain background code references, not medical-paper code evidence. |

## Revised Gap Evidence Matrix

| Gap | Revised support | Weak/uncertain support | Audit decision |
|---|---|---|---|
| G1 Limited-label + cross-dataset generalization rarely studied together for lightweight medical ViTs | Verified: P01, P03, P04, P08, P13, P14, P25, P31, P35, P36 | None essential; P14 is adjacent VLM benchmark. | Keep. Meaningful because evidence is fragmented across limited-data, medical classification, federated/domain-shift, and efficient-backbone papers rather than unified. |
| G2 Reproducibility/code uneven in medical transformer classification | Verified negative/limited-code: P02; verified private-data/code concerns: P05; partially verified: P06/P07; verified counterexamples: P04, P08, P13, P14, P15, P19, P25 | P27 should be removed. | Keep but weaken. It should be framed as "uneven reproducibility across direct medical transformer classifiers" rather than all medical classification papers. |
| G3 Multi-view/volumetric transformers need lightweight missing-view/slice evaluation | Verified: P01, P04, P05, P06, P15, P23 | P07 partial. | Keep. Meaningful because verified papers address multi-plane, variable-length, multi-phase, and multi-view settings, but not a unified lightweight missing-view protocol. |
| G4 VLMs improve few-shot/OOD transfer, but lightweight classifier distillation is under-tested | Verified: P09, P11, P14, P15, P16, P18, P19, P23, P24 | P10/P26 partial. | Keep after removing P21 and marking P10/P26 weak. Meaningful because VLM evidence is strong, but the small-student/distillation angle is not directly resolved. |
| G5 Long-tail CXR classification not integrated with lightweight ViT adaptation | Verified: P13, P25, P31, P35, P36 | P20/P22 peripheral; not needed as primary support. | Keep but narrow. Meaningful if framed as a low-label/long-tail lightweight-backbone experiment, not a new long-tail loss. |
| G6 Strong papers are too complete/domain-specific for easy extension | Verified: P14, P15, P23, P25, P37 | None essential. | Keep. This is a valid feasibility warning, not a research gap. |

Revisions needed in original gap file:

- Remove P27 from G2.
- Move P10/P26 into "weak support" for G4.
- Mark G2 confidence down from 0.72 to about 0.62.
- Mark G4 confidence up only for VLM support, but down for "lightweight distillation" specificity: about 0.64.
- Add explicit "verified support" and "weak support" columns.

## Idea Audit

| Idea | Required elements present? | Audit judgment | Revision |
|---|---|---|---|
| I1 Cross-dataset low-label benchmark for lightweight medical ViTs | Hypothesis, datasets, baselines, metrics, MVE, kill criteria, failure interpretation present. | Keep as top idea, but lower novelty score. It is benchmark-like, so contribution must be evidence/protocol plus one compact adaptation recipe. | Score 86 -> 82. |
| I2 Slice-efficient transformer aggregation for variable-length 3D classification | Hypothesis, datasets, baselines, metrics present; kill criteria mostly via top-idea section only. | Keep but downgrade. Data access and volumetric compute are substantial, and P06/P07 support is weaker than P01/P04/P05. | Score 78 -> 72. Add explicit kill criteria. |
| I3 VLM-to-lightweight classifier distillation | Hypothesis/datasets/baselines/metrics present; MVE and kill criteria need more detail. | Keep as speculative/medium-risk. It depends on VLM weights, domain-specific data, and careful teacher-student baselines. | Score 75 -> 70. |
| I4 Long-tail contrastive lightweight ViT for CXR | Hypothesis, datasets, baselines, metrics present; MVE implicit. | Keep but narrow. P25 is strong and may already occupy the long-tail contribution; novelty must be lightweight-backbone and label-budget analysis. | Score 72 -> 68. |
| I5 Federated block-sampled lightweight ViT | Hypothesis/datasets/baselines/metrics present; compute/systems risk high. | Downgrade to backup idea. Systems complexity and federated setup make it harder for a first thesis/demo. | Score 66 -> 60. |

Revised ranking:

1. I1 Cross-dataset low-label benchmark for lightweight medical ViT classifiers, 82, Keep.
2. I2 Slice-efficient transformer aggregation for variable-length 3D classification, 72, Promising if data available.
3. I3 VLM-to-lightweight classifier distillation, 70, Promising but higher risk.
4. I4 Long-tail contrastive lightweight ViT for CXR, 68, Narrow thesis idea.
5. I5 Federated block-sampled lightweight ViT, 60, Backup/defer.

## Revised PPT Outline Audit

The outline is cluster/gap/idea-driven and is suitable for a supervisor meeting. It is not one-paper-per-slide.

Recommended small revisions:

1. Slide 2 should say "7 direct/low-label core papers plus foundational/adjacent anchors" rather than "10 core papers".
2. Slide 7 should separate "Direct core papers" from "Background/adjacent anchors".
3. Slide 8 should show code status after audit: verified code, code-unverified, and reproducibility caution.
4. Slide 9 should show verified support vs weak support for each gap.
5. Backup slides should include:
   - Core paper cards for P01, P02, P04, P05, P08, P13, P25.
   - Adjacent benchmark cards for P14, P15, P19, P24.
   - Dataset mapping slide: HAM10000/ISIC, NIH ChestXRay14, MIMIC-CXR/CheXpert access constraints, MedMNIST sanity-check role.
   - Code verification table.
   - Excluded/uncertain paper table.

## Remaining Manual Verification Tasks

- Open and verify detail pages for P07, P10, P17, P20, P21, P22, P26, P27, P29 before keeping them in the candidate pool.
- Correct P07 title and remove "missing modalities" unless official page confirms that exact formulation.
- Verify P10 M-FLAG from an official MICCAI page, not only program/PDF/reference snippets.
- Inspect GitHub READMEs for P09 and P24 more deeply if code quality or reproduction will be discussed.
- Do not use P27 for any evidence until an official MICCAI source is found.
- Convert the candidate table into a stricter schema with columns for `accepted venue proof`, `code proof`, `verified support role`, and `use in gaps`.

## Final Recommendation

**Keep after revision.**

The demo is a valuable example of the skill's intended workflow, especially because it surfaces uncertainty, too-complete papers, and feasible idea ranking. It is not reliable enough to keep unchanged because several entries need downgrades or clearer status labels. After applying this audit's revisions, it can be kept as a realistic example output with a visible caveat: "controlled demo; not publication-ready; some candidates require manual verification."
