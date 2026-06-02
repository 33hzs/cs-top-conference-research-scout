# Idea Seeds and Ranked Final Ideas

## Paper-Level Idea Seeds

| Seed ID | Source paper(s) | Decision | Seed |
|---|---|---|---|
| S01 | P01, P04 | Keep | Lightweight slice/view aggregation for 3D medical classification with variable-length and cross-dataset tests. |
| S02 | P02 | Keep | Compare Med-Former-style medical transformer against MobileViT/CvT/EfficientFormer under limited labels. |
| S03 | P03, P31 | Keep | Adapt small-data ViT training/distillation recipes to medical datasets with strict label budgets. |
| S04 | P05, P07 | Merge with caution | Missing-phase/multi-modal robust lightweight transformer for clinical classification; P07 is weak support until official details are checked. |
| S05 | P08 | Keep | Federated/block-sampled lightweight ViT for center-shifted skin classification. |
| S06 | P10, P11 | Merge | Distill medical VLM representations into compact classifiers. |
| S07 | P13 | Keep | Use pseudo-loss reliability as a label-efficient baseline and possible add-on for small ViTs. |
| S08 | P14 | No idea | Too complete as a benchmark; use as evaluation reference rather than direct extension. |
| S09 | P15, P23 | Merge | Multi-view mammography VLM distillation into lightweight classifiers. |
| S10 | P24, P26 | Keep | Few-shot/OOD-aware evaluation protocol for lightweight classifiers. |
| S11 | P25 | Keep | Long-tail contrastive loss on lightweight ViT backbones for CXR multi-label classification. |
| S12 | P30, P34, P37 | Reject | Foundational and broad; not a feasible direct medical idea without a narrower gap. |
| S13 | P35, P36 | Keep | Efficient backbone swap study under limited medical labels and domain shift. |

## Merged and Ranked Ideas

| Rank | Idea ID | Title | Type | Supporting papers | Hypothesis | Datasets | Baselines | Metrics | Score | Recommendation |
|---:|---|---|---|---|---|---|---|---|---:|---|
| 1 | I1 | Cross-dataset low-label benchmark for lightweight medical ViT classifiers | Benchmark / evaluation + efficiency | P01, P03, P04, P08, P13, P14, P25, P31, P35, P36 | Small ViT variants with explicit inductive bias and label-efficient training will show different robustness/efficiency tradeoffs than CNNs under low labels and cross-dataset shift. | MedMNIST subsets, HAM10000/ISIC, NIH ChestXRay14; MIMIC-CXR if credentialed | ResNet/DenseNet, ViT-tiny, Swin-tiny, CvT, MobileViT, EfficientFormer, PEFAT where applicable | AUC, balanced accuracy, macro-F1, ECE, params, FLOPs, train/inference time | 82 | Top recommendation after audit: feasible and reproducible, but novelty must be framed as protocol plus compact adaptation rather than a guaranteed new model contribution. |
| 2 | I2 | Slice-efficient transformer aggregation for variable-length 3D classification under dataset shift | Efficient modeling / robustness | P01, P04, P05, P06; weak support P07 | A lightweight aggregator with slice/view dropping augmentation can retain diagnostic signal while reducing compute and improving robustness to variable acquisition. | OCT volume datasets listed by P04; ADNI/AIBL/OASIS if accessible; public CT/MRI alternatives | VLFAT, M3T, pooling, CNN+LSTM, ViViT-lite | Balanced accuracy, AUC, calibration, memory, slice budget sensitivity | 72 | Promising if data are available; kill if simple pooling/CNN baselines match accuracy at lower memory. |
| 3 | I3 | VLM-to-lightweight classifier distillation for few-shot medical classification | Cross-domain transfer / distillation | P09, P11, P14, P15, P16, P23, P24; weak support P10/P26 | Medical VLMs can provide class-level or prototype supervision that improves small ViT classifiers in few-shot/OOD settings without deploying a large VLM at inference. | CXR, mammography if available, skin lesions, MedMNIST | Few-shot MedVLMs benchmark, linear probe, CLIP/MedCLIP-style features, MobileViT/CvT student | Few-shot AUC/F1, OOD AUROC, params, latency | 70 | Promising but speculative; kill if teacher features do not beat ordinary supervised pretraining or require excessive inference/training cost. |
| 4 | I4 | Long-tail contrastive lightweight ViT for multi-label chest X-ray classification | Data-centric / long-tail robustness | P13, P25, P35, P36; weak support P20/P22 | Weighted stratified contrastive learning can improve rare-label representations in small ViT backbones under limited labels. | NIH ChestXRay14, MIMIC-CXR if credentialed | ws-MulSupCon, DenseNet, ResNet, MobileViT, EfficientFormer | mAUC, per-class AUC, macro-F1, rare-class recall, calibration | 68 | Keep narrow; P25 is already strong, so the contribution must be lightweight-backbone and low-label analysis. |
| 5 | I5 | Federated block-sampled lightweight ViT for center-shifted skin or retinal classification | Federated / domain generalization | P08, P19, P24; weak support P20 | Block sampling and partial client-side adaptation can reduce communication while improving cross-center robustness. | FedISIC2019, HAM10000 partitions, retinal/OCT if available | FedAvg, FedProx, SCAFFOLD, MOON, FeSViBS | Balanced accuracy, client fairness, communication, compute | 60 | Backup/defer: systems complexity and federated setup make it harder to execute cleanly than I1. |

## Top-Idea Minimum Viable Experiment

Idea: I1, cross-dataset low-label benchmark for lightweight medical ViT classifiers.

First experiment:

1. Pick one 2D modality first: skin lesions with HAM10000/ISIC or chest X-ray with NIH ChestXRay14 plus CheXpert/MIMIC-CXR if access is available.
2. Use 1%, 5%, and 10% labeled training subsets.
3. Train/evaluate DenseNet or ResNet, ViT-tiny, CvT-small, MobileViT, and EfficientFormer with identical preprocessing.
4. Add one label-efficient method: DeiT-style distillation or PEFAT-style semi-supervised selection if unlabeled data is available.
5. Evaluate same-dataset and cross-dataset transfer.

Validation result: a lightweight transformer variant or label-efficient recipe improves balanced accuracy/macro-F1 or calibration under low labels without worse compute than CNN baselines.

Kill criteria: if CNN baselines dominate across label budgets and cross-dataset tests, and transformer variants require higher compute or unstable tuning, stop model-design work and pivot to benchmark/reporting or data-centric analysis.

Failure interpretation: a negative result is still useful if it shows that lightweight ViTs are not robust under specific medical low-label/domain-shift settings; this could become a negative-result or benchmark contribution.
