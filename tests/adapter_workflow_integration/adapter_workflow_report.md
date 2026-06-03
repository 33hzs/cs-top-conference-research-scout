# Final Research Scout Report

> This report is a research-scouting artifact. Provenance summaries help evidence hygiene, but they do not prove publication-grade correctness. Human verification against official sources and paper reading remain required.

## 1. Research Scope and Assumptions
_Fill in topic, venues, years, inclusion rules, and constraints._

## 2. Search Strategy and Sources
_Fill in source priority and search queries. Preserve provenance._

## 3. Candidate Paper Pool
| paper_id | title | year | venue | paper_type | acceptance_verification_status | screening_score | category | caution |
|---|---|---|---|---|---|---|---|---|
| INT-ARES | ARES: An Automated Evaluation Framework for Retrieval-Augmented Generation Systems | 2024 | NAACL | main conference | verified | 60.8 | Peripheral |  |
| INT-ACL-FINDINGS | Structured Pruning for Large Language Models Using Coupled Components Elimination and Minor Fine-tuning | 2024 | NAACL | findings | partially_verified | 49.8 | Excluded | non-main paper type; do not treat as main-conference evidence |
| INT-SELF-RAG | Self-RAG: Learning to Retrieve, Generate, and Critique through Self-Reflection | 2024 | ICLR 2024 oral | openreview record | verified | 65.0 | Strong Candidate |  |
| INT-M3T | M3T: Three-Dimensional Medical Image Classifier Using Multi-Plane and Multi-Slice Transformer | 2022 | CVPR | main conference | verified | 62.5 | Peripheral |  |
| INT-BEIR | BEIR: A Heterogeneous Benchmark for Zero-shot Evaluation of Information Retrieval Models | 2021 | NeurIPS Datasets and Benchmarks | metadata | partially_verified | 62.5 | Peripheral | metadata/partial verification; acceptance remains cautious |
| INT-ARXIV-ONLY | Retrieval-Augmented Generation for Large Language Models: A Survey | 2023 | arXiv | preprint | preprint_only | 49.2 | Peripheral | preprint-only; not accepted without independent verification |

## 3.1 Source And Verification Summary
| paper_id | provenance_summary | verified_fields | uncertain_fields | source_links | code_verification_status | notes |
|---|---|---|---|---|---|---|
| INT-ARES | acl (official_proceedings): https://aclanthology.org/2024.naacl-long.20/ | title, year, venue, paper_type, acl_url | code | official_url: https://aclanthology.org/2024.naacl-long.20/; acl_url: https://aclanthology.org/2024.naacl-long.20/ |  | acl: ACL Anthology official page verifies ACL-family paper metadata and type. |
| INT-ACL-FINDINGS | acl (official_proceedings): https://aclanthology.org/2024.findings-naacl.1/ | title, year, venue, paper_type, acl_url | main_conference_status, code | acl_url: https://aclanthology.org/2024.findings-naacl.1/ |  | acl: ACL Anthology page is verified, but this is not a main-conference research paper. |
| INT-SELF-RAG | openreview (official_review_platform): https://openreview.net/forum?id=hSyW5go0v8 | title, venue, status, openreview_url | code | official_url: https://openreview.net/forum?id=hSyW5go0v8; openreview_url: https://openreview.net/forum?id=hSyW5go0v8 |  | openreview: OpenReview status/venue text explicitly indicates accepted/poster/oral/spotlight status. |
| INT-M3T | cvf (official_proceedings): https://openaccess.thecvf.com/content/CVPR2022/html/Jang_M3T_Three-Dimensional_Medical_Image_Classifier_Using_Multi-Plane_and_Multi-Slice_Transformer_CVPR_2022_paper.html | title, year, venue, paper_type, cvf_url | code | official_url: https://openaccess.thecvf.com/content/CVPR2022/html/Jang_M3T_Three-Dimensional_Medical_Image_Classifier_Using_Multi-Plane_and_Multi-Slice_Transformer_CVPR_2022_paper.html; cvf_url: https://openaccess.thecvf.com/content/CVPR2022/html/Jang_M3T_Three-Dimensional_Medical_Image_Classifier_Using_Multi-Plane_and_Multi-Slice_Transformer_CVPR_2022_paper.html |  | cvf: CVF Open Access main proceedings page verifies accepted CVPR/ICCV/ECCV paper status. |
| INT-BEIR | dblp (trusted_metadata): https://dblp.org/rec/conf/nips/Thakur0RSG21 | title, year, venue, dblp_url | paper_type, acceptance_status, oral_poster_spotlight, code | dblp_url: https://dblp.org/rec/conf/nips/Thakur0RSG21 |  | dblp: DBLP verifies CS bibliographic metadata but does not by itself prove full official proceedings context when ambiguous. |
| INT-ARXIV-ONLY | arxiv (preprint_only): http://arxiv.org/abs/2312.10997v5 | title, authors, arxiv_url | accepted_status, venue, paper_type | arxiv_url: https://arxiv.org/abs/2312.10997 |  | arxiv: arXiv verifies preprint metadata only and must never be used to verify accepted conference status. |

## 4. Research Gap Evidence Matrix
_No records provided._

## 5. Merged Final Research Ideas
_No records provided._

## 6. Minimum Viable Experiment Plan
_Define the first experiment, validation result, and kill result._

## 7. Risk Analysis
_List technical, data, compute, novelty, and evaluation risks._

## 8. PPT Outline
_Generate with build_ppt_outline.py or fill from template._

## 9. References and Source Links
### INT-ARES
- Provenance: acl (official_proceedings): https://aclanthology.org/2024.naacl-long.20/
- Uncertain fields: code

### INT-ACL-FINDINGS
- Provenance: acl (official_proceedings): https://aclanthology.org/2024.findings-naacl.1/
- Uncertain fields: main_conference_status, code
- Caution: non-main paper type; do not treat as main-conference evidence

### INT-SELF-RAG
- Provenance: openreview (official_review_platform): https://openreview.net/forum?id=hSyW5go0v8
- Uncertain fields: code

### INT-M3T
- Provenance: cvf (official_proceedings): https://openaccess.thecvf.com/content/CVPR2022/html/Jang_M3T_Three-Dimensional_Medical_Image_Classifier_Using_Multi-Plane_and_Multi-Slice_Transformer_CVPR_2022_paper.html
- Uncertain fields: code

### INT-BEIR
- Provenance: dblp (trusted_metadata): https://dblp.org/rec/conf/nips/Thakur0RSG21
- Uncertain fields: paper_type, acceptance_status, oral_poster_spotlight, code
- Caution: metadata/partial verification; acceptance remains cautious

### INT-ARXIV-ONLY
- Provenance: arxiv (preprint_only): http://arxiv.org/abs/2312.10997v5
- Uncertain fields: accepted_status, venue, paper_type
- Caution: preprint-only; not accepted without independent verification


## 10. Uncertainty / Verification Checklist
- [ ] Accepted venue verified
- [ ] arXiv-only papers labeled as preprints
- [ ] Code links checked
- [ ] Dataset availability checked
- [ ] Major claims tied to sources
