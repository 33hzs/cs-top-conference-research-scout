# Final Research Scout Report

> This report is a research-scouting artifact. Provenance summaries help evidence hygiene, but they do not prove publication-grade correctness. Human verification against official sources and paper reading remain required.

## 1. Research Scope and Assumptions
_Fill in topic, venues, years, inclusion rules, and constraints._

## 2. Search Strategy and Sources
_Fill in source priority and search queries. Preserve provenance._

## 3. Candidate Paper Pool
| paper_id | title | year | venue | paper_type | acceptance_verification_status | screening_score | category | caution |
|---|---|---|---|---|---|---|---|---|
| RPT-ACL | Synthetic Verified ACL Main Paper | 2024 | ACL | main conference | verified | 78.5 | Strong Candidate |  |
| RPT-FINDINGS | Synthetic ACL Findings Paper | 2024 | NAACL | findings | partially_verified | 49.8 | Excluded | non-main paper type; do not treat as main-conference evidence |
| RPT-DBLP | Synthetic DBLP Metadata Paper | 2021 | NeurIPS Datasets and Benchmarks | metadata | partially_verified | 62.5 | Peripheral | metadata/partial verification; acceptance remains cautious |
| RPT-ARXIV | Synthetic arXiv Preprint | 2023 | arXiv | preprint | preprint_only | 49.2 | Peripheral | preprint-only; not accepted without independent verification |
| RPT-UNCERTAIN | Synthetic Uncertain Record | 2025 | Unknown | uncertain | uncertain | 42.0 | Excluded | uncertain verification |

## 3.1 Source And Verification Summary
| paper_id | provenance_summary | verified_fields | uncertain_fields | source_links | code_verification_status | notes |
|---|---|---|---|---|---|---|
| RPT-ACL | acl (official_proceedings): https://aclanthology.org/2024.acl-long.1/ | title, year, venue, paper_type, acl_url | code | official_url: https://aclanthology.org/2024.acl-long.1/; acl_url: https://aclanthology.org/2024.acl-long.1/ |  | Synthetic fixture: ACL Anthology page verifies paper metadata. |
| RPT-FINDINGS | acl (official_proceedings): https://aclanthology.org/2024.findings-naacl.1/ | title, year, venue, paper_type, acl_url | main_conference_status, code | acl_url: https://aclanthology.org/2024.findings-naacl.1/ |  | Synthetic fixture: Findings paper is verified as Findings, not main conference. |
| RPT-DBLP | dblp (trusted_metadata): https://dblp.org/rec/conf/nips/Synthetic21 | title, year, venue, dblp_url | paper_type, acceptance_status, oral_poster_spotlight, code | dblp_url: https://dblp.org/rec/conf/nips/Synthetic21 |  | Synthetic fixture: DBLP verifies metadata only. |
| RPT-ARXIV | arxiv (preprint_only): https://arxiv.org/abs/2301.00001 | title, authors, arxiv_url | accepted_status, venue, paper_type | arxiv_url: https://arxiv.org/abs/2301.00001 |  | Synthetic fixture: arXiv is preprint-only. |
| RPT-UNCERTAIN | openreview (official_review_platform): https://openreview.net/forum?id=synthetic | title | venue, paper_type, accepted_status |  |  | Synthetic fixture: source match was ambiguous. |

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
### RPT-ACL
- Provenance: acl (official_proceedings): https://aclanthology.org/2024.acl-long.1/
- Uncertain fields: code

### RPT-FINDINGS
- Provenance: acl (official_proceedings): https://aclanthology.org/2024.findings-naacl.1/
- Uncertain fields: main_conference_status, code
- Caution: non-main paper type; do not treat as main-conference evidence

### RPT-DBLP
- Provenance: dblp (trusted_metadata): https://dblp.org/rec/conf/nips/Synthetic21
- Uncertain fields: paper_type, acceptance_status, oral_poster_spotlight, code
- Caution: metadata/partial verification; acceptance remains cautious

### RPT-ARXIV
- Provenance: arxiv (preprint_only): https://arxiv.org/abs/2301.00001
- Uncertain fields: accepted_status, venue, paper_type
- Caution: preprint-only; not accepted without independent verification

### RPT-UNCERTAIN
- Provenance: openreview (official_review_platform): https://openreview.net/forum?id=synthetic
- Uncertain fields: venue, paper_type, accepted_status
- Caution: uncertain verification
- Warnings: {'source': 'openreview', 'category': 'ambiguous_match'}


## 10. Uncertainty / Verification Checklist
- [ ] Accepted venue verified
- [ ] arXiv-only papers labeled as preprints
- [ ] Code links checked
- [ ] Dataset availability checked
- [ ] Major claims tied to sources
