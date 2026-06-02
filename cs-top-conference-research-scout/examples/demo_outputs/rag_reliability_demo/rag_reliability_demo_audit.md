# Audit: RAG Reliability Demo Outputs

Audit date: 2026-06-02  
Audited files:

- `rag_reliability_demo_report.md`
- `rag_reliability_candidate_papers.md`
- `rag_reliability_gap_evidence_matrix.md`
- `rag_reliability_ideas.md`

## Audit Summary

Recommendation: **keep after revision**.

The second demo does validate that `cs-top-conference-research-scout` generalizes beyond the medical image classification example. It successfully follows the same workflow: source-prioritized search, candidate screening, paper-type separation, cluster synthesis, gap evidence analysis, idea ranking, and supervisor-meeting outline generation.

The original RAG demo was useful but too generous in its Direct Core set. Several accepted RAG method papers are important anchors, but they are not primarily RAG evaluation or RAG reliability papers. I revised the demo so Direct Core now means direct RAG evaluation, factuality, attribution, conflict, uncertainty, or reliability evidence. Method-only, retrieval-only, efficiency, Findings, demo, applied-track, and out-of-scope papers are separated.

## Key Downgrades

| Paper | Previous label | Revised label | Reason |
|---|---|---|---|
| R07 Active Retrieval Augmented Generation | Direct Core | Strong Candidate | Accepted EMNLP main paper, but primarily a RAG method/dynamic retrieval paper rather than evaluation/reliability core. |
| R08 IRCoT | Direct Core | Strong Candidate | Accepted ACL main paper, but primarily multi-step retrieval/reasoning method evidence. |
| R09 RECOMP | Direct Core | Strong Candidate | Accepted ICLR paper, but primarily context compression/selective augmentation. |
| R10 REPLUG | Direct Core | Strong Candidate | Accepted NAACL main paper, but primarily black-box RAG method/deployment evidence. |
| R13 RankRAG | Direct Core | Strong Candidate | Accepted NeurIPS main paper, but primarily ranking-plus-generation method evidence. |
| R20 R-Eval | Strong Candidate | Strong Adjacent / Applied | KDD ADS track, not KDD research track. |
| R21 Face4Rag | Strong Candidate | Strong Adjacent / Applied | KDD ADS track, not KDD research track. |
| G6 multilingual gap | Medium-confidence gap | Exploratory / weak-support gap | Support is mainly Findings/ADS/out-of-scope rather than direct main-track core. |
| I4 utility-aware retriever evaluation | Score 72 | Score 68 | Much evidence is method/background support, and SIGIR records are program-verified only. |
| I5 multilingual stress test | Score 66 | Score 58 | Main support is Findings/ADS; keep as backup only. |

## Key Upgrades

No major paper category upgrades were needed. The useful clarification is that:

- R14 CRAG and R15 ClashEval remain Direct Core only because they are explicitly labeled **Benchmark Anchors** from the NeurIPS Datasets and Benchmarks track.
- R16, R17, and R18 remain Direct Core but are now marked **program-verified; detail page not opened** where appropriate.

## Revised Direct Core Set

Direct Core after audit:

- R01 ARES, NAACL 2024
- R02 ALCE, EMNLP 2023
- R03 RAGTruth, ACL 2024
- R04 TRAQ, NAACL 2024
- R05 Self-RAG, ICLR 2024
- R06 RAG-QA Arena, EMNLP 2024
- R11 INFO-RAG, ACL 2024
- R12 SEER, EMNLP 2024
- R14 CRAG, NeurIPS 2024 Datasets and Benchmarks, benchmark/core anchor
- R15 ClashEval, NeurIPS 2024 Datasets and Benchmarks, benchmark/core anchor
- R16 Evaluating Retrieval Quality in RAG, SIGIR 2024, program-verified
- R17 Are LLMs Good at Utility Judgments?, SIGIR 2024, program-verified
- R18 FoRAG, KDD 2024 Research Track, program-verified

## Revised Candidate Tiering

- Direct Core: 13 papers.
- Strong Candidate / method or adjacent support: 13 papers.
- Peripheral: 3 papers.
- Background / Foundational: 4 papers.
- Excluded / outside requested scope: 2 papers.

The revised tiering is healthier than the original because it does not treat every accepted RAG method paper as direct reliability evidence.

## Revised Gap Evidence Matrix

The gap matrix was revised directly:

- G1 remains strong but confidence was reduced from 0.82 to 0.80 because some retrieval-utility support is program-verified.
- G3 moved R23 from verified support to weak/uncertain support because it is NAACL Findings, not NAACL main.
- G4 now uses R01/R16/R17 as verified support and moves RankRAG/BEIR/general search-preference support to weak/background.
- G5 moved RECOMP and RAGAs-style tooling to weak support and added a code/data verification caution.
- G6 was weakened to an exploratory scoped-demo gap because its support is mainly Findings/ADS/out-of-scope.

## Revised Idea Ranking

| Rank | Idea | Revised score | Audit decision |
|---:|---|---:|---|
| 1 | Conflict-aware RAG evaluation under controlled evidence perturbations | 82 | Keep as top recommendation. Feasible for a graduate project with small human validation. |
| 2 | Low-cost calibrated RAG evaluator with uncertainty intervals | 76 | Keep; external tooling support is weak/out-of-scope. |
| 3 | Sentence-level attribution for long-form RAG across domains | 72 | Keep; Findings/deployment support is secondary. |
| 4 | Utility-aware retriever evaluation for RAG answer quality | 68 | Keep but downgraded; more IR-heavy and partly background-supported. |
| 5 | Multilingual non-answerability and irrelevant-evidence stress test | 58 | Backup only; direct main-track evidence is limited. |

## PPT Outline Audit

The outline is cluster/gap/idea-driven, not one paper per slide. I revised it so slide 7 separates direct core papers, benchmark anchors, and program-verified SIGIR/KDD papers. Backup slides now distinguish core paper cards from method/background anchor cards.

The deck remains suitable for a supervisor meeting: simple, evidence-driven, table/matrix-oriented, and PPTX-free.

## Code/Data Verification Audit

No paper should be described as reproducibility-verified. The demo now uses cautious labels:

- `listed by paper/page; repository not inspected`
- `GitHub listed by proceedings; repository not inspected`
- `code not verified`
- `benchmark data/code not inspected`

This is appropriate for a controlled demo but not enough for publication-ready reproduction claims.

## Remaining Manual Verification Tasks

- Open ACM Digital Library or DOI detail pages for R16, R17, R18, and R19.
- Inspect GitHub/data repositories for R01, R02, R04, R05, R06, R14, R15, and any paper used in a future reproducibility claim.
- Verify whether R31 has an ACL Anthology page, not only DBLP/proceedings evidence.
- Do full PDF-level reading before extracting metrics, datasets, or experimental results.
- Re-run a targeted WWW/The Web Conference search if the demo will be compared across all requested venues.

## Final Recommendation

**Keep after revision.**

The demo is reliable enough as a second controlled example of the skill workflow after the direct-core downgrades and evidence hygiene fixes. It should not be presented as publication-ready or exhaustive. Its main validation value is that the skill handled a different CS area, separated paper types, avoided arXiv/workshop overclaiming, produced cluster/gap-driven synthesis, and generated feasible research ideas with kill criteria.
