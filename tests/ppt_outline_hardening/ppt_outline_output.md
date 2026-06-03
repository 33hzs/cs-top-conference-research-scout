# Research Scout PPT Outline

| Slide | Action title | Exhibit | Speaker notes |
|---:|---|---|---|
| 1 | This project scouts a focused CS research direction | Title slide | State topic, scope, and meeting goal. |
| 2 | The strongest opportunity is selected from verified literature gaps | Executive summary | Name top recommendation and evidence basis. |
| 3 | The topic matters because current systems still leave measurable gaps | Motivation | Connect task importance to datasets, users, or deployment. |
| 4 | The search prioritizes official top-conference sources over secondary claims | Source strategy and evidence hygiene table | Verification: partially_verified=2, preprint_only=1, uncertain=1, verified=1. Paper types: findings=1, main=1, metadata-only=1, preprint=1, uncertain=1. Treat preprints, metadata-only, Findings/demo/workshop, and uncertain records cautiously. |
| 5 | The literature clusters by task, method, dataset, and limitation type | Taxonomy matrix | Explain clusters rather than one paper at a time. |
| 6 | Core paper clusters reveal recurring technical and evaluation patterns | Cluster matrix | RAG evaluation / evaluation framework: PPT-ACL; model compression / pruning: PPT-FINDINGS; benchmarking / dataset/benchmark: PPT-DBLP; survey / background: PPT-ARXIV |
| 7 | Representative papers define the current frontier | Top paper table | PPT-ACL Synthetic Verified ACL Main Paper (78.5; verified); PPT-DBLP Synthetic DBLP Metadata Paper (62.5; partially_verified, metadata/partial); PPT-FINDINGS Synthetic ACL Findings Paper (49.8; partially_verified, non-main findings); PPT-ARXIV Synthetic arXiv Preprint (49.2; preprint_only, preprint-only); PPT-UNCERTAIN Synthetic Uncertain Record (42.0; uncertain, uncertain) |
| 8 | Code and data availability shape feasible research directions | Candidate ranking and code table | 0/5 papers list code URLs; verification status counts: unknown=5 |
| 9 | Evidence-backed gaps narrow the idea space | Gap Evidence Matrix | G1: Reliability evaluation remains inconsistent across RAG settings (support=3, score=82) |
| 10 | Idea 1: Evidence-Calibrated RAG Reliability Evaluation is testable with a minimum viable experiment | Idea card | Score: 84. Explain hypothesis, baselines, metrics, risk, and kill criteria. |
| 11 | Idea 2: Placeholder idea 2: compare against feasible baselines is testable with a minimum viable experiment | Idea card | Score: TBD. Explain hypothesis, baselines, metrics, risk, and kill criteria. |
| 12 | Idea 3: Placeholder idea 3: define only after gap evidence is verified is testable with a minimum viable experiment | Idea card | Score: TBD. Explain hypothesis, baselines, metrics, risk, and kill criteria. |
| 13 | Comparing ideas shows the recommended path has the best evidence-feasibility tradeoff | Idea ranking table | Explain why weaker ideas are deferred. |
| 14 | The first experiment should validate the core hypothesis before scaling | MVE timeline | Define 1-week, 1-month, and 3-month plan. |
| 15 | The next step is a small reproducible experiment with explicit kill criteria | Risks, evidence cautions, and references | End with next actions, citations, and remaining verification work. |

## Backup Slides

- Core paper cards
- Full candidate paper table
- Detailed gap evidence
- Dataset and benchmark summary
- Code availability table
- Extended references

## Backup Paper Card Suggestions

- PPT-ACL: Synthetic Verified ACL Main Paper; status=verified; type=main conference; caution=none; sources=acl/official_proceedings
- PPT-DBLP: Synthetic DBLP Metadata Paper; status=partially_verified; type=metadata; caution=metadata/partial; sources=dblp/trusted_metadata
- PPT-FINDINGS: Synthetic ACL Findings Paper; status=partially_verified; type=findings; caution=non-main findings; sources=acl/official_proceedings
- PPT-ARXIV: Synthetic arXiv Preprint; status=preprint_only; type=preprint; caution=preprint-only; sources=arxiv/preprint_only
- PPT-UNCERTAIN: Synthetic Uncertain Record; status=uncertain; type=uncertain; caution=uncertain; sources=openreview/official_review_platform
