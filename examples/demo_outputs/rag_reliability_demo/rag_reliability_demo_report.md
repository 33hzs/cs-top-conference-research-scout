# Demo Research Scout Report: RAG Evaluation and Retrieval-Augmented Generation Reliability

Demo date: 2026-06-02  
Skill: `cs-top-conference-research-scout`  
Scope: SIGIR, ACL, EMNLP, NAACL, WWW / The Web Conference, KDD, ICLR, NeurIPS, 2021-2026  
Depth: standard review + idea-mining  
PPTX: not generated  
Publication status: controlled demo report, not publication-ready.

## 1. Research Plan and Assumptions

Goal: test whether the skill workflow generalizes beyond medical image classification by scouting top-venue work on RAG evaluation and RAG reliability.

Assumptions:

- Main-conference and official proceedings sources are preferred.
- arXiv-only papers are not treated as accepted conference papers.
- Workshop, demo, Findings, journal, and applied-track papers are explicitly distinguished.
- RAG reliability includes evaluation, hallucination, attribution, evidence conflict, retrieval utility, abstention/uncertainty, robustness, and reproducibility.
- This demo prioritizes workflow reliability over an exhaustive perfect literature review.
- No PPTX is generated.

Execution plan:

1. Search official proceedings and trusted pages first.
2. Build a candidate pool with source provenance.
3. Separate direct core papers from strong adjacent, peripheral, background, too-complete, and excluded papers.
4. Verify venue status where possible.
5. Cluster papers by evaluation target, method family, data setting, and reliability failure mode.
6. Build a gap matrix with verified support separated from weak/uncertain support.
7. Generate paper-level idea seeds without forcing every paper to produce an idea.
8. Merge and rank 3-5 final research ideas.
9. Produce a supervisor-meeting slide outline.

## 2. Search Queries and Source Strategy

Primary source order used:

1. ACL Anthology for ACL, EMNLP, NAACL, Findings, and demo-track records.
2. OpenReview for ICLR records.
3. NeurIPS proceedings for main and Datasets and Benchmarks track records.
4. SIGIR official proceedings page for SIGIR 2024 records.
5. KDD official research-track and ADS-track pages for KDD 2024 records.
6. DBLP as a cross-check for selected ACL/EMNLP records.
7. arXiv, project pages, GitHub, and secondary pages only as supplementary discovery aids.

Representative queries:

- `site:aclanthology.org RAG evaluation retrieval augmented generation NAACL 2024`
- `site:aclanthology.org ALCE citation evaluation EMNLP 2023`
- `site:aclanthology.org RAGTruth ACL 2024`
- `site:openreview.net Self-RAG ICLR 2024`
- `site:proceedings.neurips.cc CRAG Comprehensive RAG Benchmark`
- `site:sigir-2024.github.io retrieval augmented generation evaluation SIGIR 2024`
- `site:kdd2024.kdd.org retrieval augmented generation factuality`
- `site:aclanthology.org retrieval augmented generation groundedness NAACL 2024`

Key verified source types:

- ACL Anthology pages show anthology IDs, proceedings volume, venue, pages, DOI, and PDF links.
- OpenReview pages show ICLR publication status such as poster/oral where available.
- NeurIPS proceedings pages show track status.
- SIGIR/KDD official program pages verify acceptance in the conference program, but detailed ACM pages were not opened for every SIGIR/KDD paper in this controlled pass.

## 3. Candidate Paper Pool

Full candidate table:

- `examples/demo_outputs/rag_reliability_demo/rag_reliability_candidate_papers.md`

Summary:

- Total candidates: 35.
- Direct Core after audit: 13, including 2 NeurIPS Datasets and Benchmarks benchmark/core anchors.
- Strong Candidate / method or adjacent support: 13.
- Peripheral: 3.
- Background / Foundational: 4.
- Excluded / outside requested venue scope: 2.
- I removed one weak SIGIR candidate during cleanup rather than preserve a shaky title just to inflate the pool.

The candidate pool reached the requested 30-50 range without filling it with arXiv-only or unverifiable papers.

## 4. Candidate Tiering

Direct Core:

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

Strong Candidate:

- R07 Active Retrieval Augmented Generation / FLARE, EMNLP 2023
- R08 IRCoT, ACL 2023
- R09 RECOMP, ICLR 2024
- R10 REPLUG, NAACL 2024
- R13 RankRAG, NeurIPS 2024
- R19 Prompt Perturbation in RAG, KDD 2024 Research Track
- R20 R-Eval, KDD 2024 ADS Track, applied-track support
- R21 Face4Rag, KDD 2024 ADS Track, applied-track support
- R22 NoMIRACL, EMNLP Findings 2024
- R23 Groundedness in RAG Long-form Generation, NAACL Findings 2024
- R24 Why So Gullible?, NAACL Findings 2024
- R25 WikiChat, EMNLP Findings 2023
- R31 Tree of Clarifications, EMNLP 2023

Peripheral:

- R26 RAGLAB, EMNLP Demo 2024
- R32 FactKB, EMNLP 2023
- R33 Large Language Models can Accurately Predict Searcher Preferences, SIGIR 2024

Background / Foundational:

- R27 KILT, NAACL 2021
- R28 BEIR, NeurIPS Datasets and Benchmarks 2021
- R29 RETRO, ICML 2022
- R30 Retrieval meets Long Context LLMs, ICLR 2024

Too Complete / Hard to Extend:

- R01 ARES: broad, well-designed framework; better used as a baseline or calibration scaffold.
- R02 ALCE: strong benchmark; a shallow "new citation benchmark" would be weak.
- R05 Self-RAG: strong training/inference framework; direct extension may require substantial model training.
- R14 CRAG and R15 ClashEval: strong benchmarks; useful for evaluation, but do not force new benchmark ideas without a missing axis.

Excluded / Outside Scope:

- R34 RAGAs, EACL Demo 2024: useful external tool, but EACL is outside the requested venue list.
- R35 Atlas, JMLR 2023: important RALM background, but outside requested venue list.

## 5. Revised Core Papers and Anchors With Verification Status

| ID | Paper | Audit role | Verification |
|---|---|---|---|
| R01 | ARES | Direct Core | Verified by ACL Anthology NAACL long-paper page. |
| R02 | ALCE | Direct Core | Verified by ACL Anthology EMNLP main page. |
| R03 | RAGTruth | Direct Core | Verified by ACL Anthology ACL long-paper page. |
| R04 | TRAQ | Direct Core | Verified by ACL Anthology NAACL long-paper page. |
| R05 | Self-RAG | Direct Core | Verified by OpenReview as ICLR 2024. |
| R06 | RAG-QA Arena | Direct Core | Verified by ACL Anthology EMNLP main page. |
| R07 | Active Retrieval Augmented Generation / FLARE | Strong method anchor | Verified by ACL Anthology EMNLP main page; downgraded because it is primarily a RAG method paper. |
| R08 | IRCoT | Strong method anchor | Verified by ACL Anthology/DBLP ACL 2023 evidence; downgraded because it is primarily multi-step QA/retrieval method evidence. |
| R09 | RECOMP | Strong efficiency anchor | Verified by OpenReview as ICLR 2024 poster; downgraded because it is primarily context compression/selective augmentation. |
| R10 | REPLUG | Strong method/deployment anchor | Verified by ACL Anthology NAACL long-paper page; downgraded because it is not primarily an evaluation/reliability paper. |
| R11 | INFO-RAG | Direct Core | Verified by ACL Anthology ACL long-paper page. |
| R12 | SEER | Direct Core | Verified by ACL Anthology EMNLP main page. |
| R13 | RankRAG | Strong method anchor | Verified by NeurIPS proceedings main-conference page; downgraded because it is primarily ranking/generation method evidence. |
| R14 | CRAG | Direct Core / Benchmark Anchor | Verified by NeurIPS Datasets and Benchmarks proceedings page. |
| R15 | ClashEval | Direct Core / Benchmark Anchor | Verified by NeurIPS Datasets and Benchmarks proceedings page. |
| R16 | Evaluating Retrieval Quality in RAG | Direct Core | Program-verified by SIGIR 2024 official proceedings page; ACM detail not opened. |
| R17 | Are LLMs Good at Utility Judgments? | Direct Core | Program-verified by SIGIR 2024 official proceedings page; ACM detail not opened. |
| R18 | FoRAG | Direct Core | Program-verified by KDD 2024 official research-track page; ACM/PDF detail not opened. |
| R27 | KILT | Background anchor | Verified by ACL Anthology NAACL 2021 page. |
| R28 | BEIR | Background anchor | Verified by OpenReview NeurIPS Datasets and Benchmarks page. |
| R29 | RETRO | Background anchor | Verified by ICML 2022 virtual page. |

## 6. Paper Cluster Matrix

| Cluster | Papers | Focus | Method / artifact family | Main reliability angle | Main limitation for idea-mining |
|---|---|---|---|---|---|
| C1 RAG evaluation frameworks and benchmarks | R01, R02, R03, R06, R14; weak/adjacent R20, R34 | Evaluation of RAG systems and outputs | LM judges, citation metrics, hallucination corpora, benchmark suites | Faithfulness, answer relevance, citation support, benchmark comparability | Several are already broad; extensions must target a missing axis; ADS/out-of-scope tools are secondary only. |
| C2 Evidence conflict, uncertainty, and abstention | R03, R04, R05, R11, R15, R24 | Trust under noisy or contradictory context | Conformal prediction, self-critique, information refinement, conflict benchmarks | Model prior vs retrieved evidence, unsupported claims, correctness guarantees | Needs controlled perturbations and human validation. |
| C3 Long-form attribution and groundedness | R02, R06; weak/adjacent R23, R25 | Long-form answers with citations/support | Sentence/claim attribution, citation support, human/LLM evaluation | Long answers can hide unsupported claims | Annotation design can dominate model contribution; Findings support is secondary. |
| C4 Retrieval utility and ranking for RAG | R01, R16, R17; method/background R13, R28, R33 | Retrieval quality as downstream answer utility | Rank-generation unification, document utility labels, retriever benchmarks | Relevance does not always imply answer usefulness | Utility labels may be generator-specific; SIGIR support is program-verified. |
| C5 Dynamic retrieval and reasoning | R05; method/adjacent R07, R08, R31 | When and what to retrieve during generation/reasoning | Active retrieval, interleaved CoT retrieval, clarification trees | Static one-shot retrieval can fail in multi-step settings | More complex pipelines increase latency and evaluation complexity; not all papers are direct reliability evidence. |
| C6 Efficiency, compression, and deployability | R12; method/background R09, R10, R26, R29, R30 | Reduce context/model/retrieval cost | Context compression, evidence extraction, black-box RAG, long-context comparison | Reliability under compute/context constraints | Efficiency gains may reduce evidence fidelity; most papers here are anchors, not primary gap support. |
| C7 Multilingual/domain-specific reliability | Weak/adjacent R21, R22, R20 | Non-English and domain-specialized RAG | Multilingual relevance assessment, Chinese factual consistency, domain knowledge toolkits | English-centric evaluation coverage | Exploratory only: support is mainly Findings/ADS in this scoped demo. |

## 7. Gap Evidence Matrix

Full matrix:

- `examples/demo_outputs/rag_reliability_demo/rag_reliability_gap_evidence_matrix.md`

Top gaps:

1. RAG evaluation remains fragmented across retrieval relevance, answer correctness, citation support, faithfulness, and utility.
2. RAG systems remain vulnerable to conflict between retrieved evidence and model priors.
3. Long-form RAG needs more reproducible sentence-level attribution evaluation.
4. Retriever quality and RAG answer quality are not reliably aligned.
5. Low-cost, calibrated RAG evaluation is still difficult for small labs.
6. Multilingual and non-English RAG reliability appears under-tested in this scoped set, but evidence is weak/adjacent.
7. Several strong papers are too complete to extend with shallow benchmark ideas.

## 8. Paper-Level Idea Seeds

Full seed table:

- `examples/demo_outputs/rag_reliability_demo/rag_reliability_ideas.md`

Important behavior in this demo:

- R14 CRAG generates no direct "make another benchmark" idea because benchmark-only work would be easy to overstate.
- Background papers R27-R30 are used as anchors, not direct idea generators.
- Findings/demo/out-of-scope papers may support ideas, but they do not carry primary gap evidence alone.

## 9. Merged and Ranked Final Ideas

| Rank | Idea | Score | Recommendation |
|---:|---|---:|---|
| 1 | Conflict-aware RAG evaluation under controlled evidence perturbations | 82 | Top recommendation: feasible and evidence-backed, with SIGIR utility support marked program-verified. |
| 2 | Low-cost calibrated RAG evaluator with uncertainty intervals | 76 | Strong thesis-sized idea; external tooling support is weak/out-of-scope. |
| 3 | Sentence-level attribution for long-form RAG across domains | 72 | Good evaluation study; Findings/deployment support stays secondary. |
| 4 | Utility-aware retriever evaluation for RAG answer quality | 68 | Useful but more IR-heavy; downgraded because much support is method/background evidence. |
| 5 | Multilingual non-answerability and irrelevant-evidence stress test for RAG | 58 | Backup only; support is mainly Findings/ADS rather than direct main-track core. |

## 10. Minimum Viable Experiment Plan for Top Idea

Top idea: conflict-aware RAG evaluation under controlled evidence perturbations.

1. Select one public QA/citation dataset first.
2. Build 200-500 examples with four retrieved-evidence conditions:
   - supportive
   - irrelevant
   - stale or incomplete
   - contradictory
3. Compare:
   - vanilla top-k RAG
   - reranked RAG
   - Self-RAG-style critique or reflection
   - abstention/conformal-style wrapper
4. Human-label a small validation set for evidence condition and claim support.
5. Report answer accuracy, supported-claim rate, contradiction rate, abstention quality, citation support, latency, and cost.

Validation result: at least one mitigation reduces unsupported or contradictory claims without unacceptable answer-quality or cost loss.

Kill criteria:

- Perturbations are unrealistic or too easy.
- Human annotators cannot agree on evidence support/contradiction.
- Metrics fail to distinguish irrelevant from contradictory retrieval.
- The experiment requires closed models or proprietary data to be meaningful.

## 11. Risk Analysis

| Risk | Level | Mitigation |
|---|---|---|
| Overclaiming automatic evaluation | High | Use a small human validation set and report uncertainty. |
| Benchmark-only novelty | Medium | Pair evaluation with one mitigation axis. |
| LLM judge instability | Medium-high | Compare multiple judges and calibrate against human labels. |
| Retrieval/citation metrics disagree | Medium | Treat disagreement as part of the research finding. |
| Domain scope too broad | Medium | Start with one dataset, then add one cross-domain test. |
| Code availability uneven | Medium | Prefer papers with official code links or simple reproducible baselines. |

## 12. Fifteen-Slide Supervisor-Meeting PPT Outline

1. Topic and goal: RAG evaluation and reliability under evidence uncertainty.
2. Executive summary: best idea is a controlled evidence-conflict evaluation plus mitigation test.
3. Motivation: RAG reduces hallucination risk but does not guarantee supported answers.
4. Search scope and verification strategy: venues, years, official sources, paper-type rules.
5. Literature taxonomy: evaluation, conflict, attribution, retrieval utility, dynamic retrieval, efficiency, multilingual reliability.
6. Core paper clusters: show C1-C7 cluster matrix.
7. Representative direct core papers: ARES, ALCE, RAGTruth, TRAQ, Self-RAG, RAG-QA Arena; benchmark anchors CRAG and ClashEval; program-verified SIGIR/KDD papers separately.
8. Candidate ranking and provenance: Direct Core vs benchmark anchors vs method/background anchors vs Findings/demo/applied/out-of-scope.
9. Gap Evidence Matrix: verified support vs weak/uncertain support.
10. Idea 1: conflict-aware RAG evaluation under controlled evidence perturbations.
11. Idea 2: low-cost calibrated RAG evaluator with uncertainty intervals.
12. Idea 3: sentence-level attribution for long-form RAG across domains.
13. Idea comparison: evidence, feasibility, datasets, compute, annotation risk, publication potential.
14. Minimum viable experiment: data, perturbation protocol, baselines, metrics, timeline, kill criteria.
15. Risks, next steps, and source links.

Backup slides:

- Core paper cards for R01-R06, R11-R12, R14-R18.
- Method/background anchor cards for R07-R10, R13, R27-R30.
- Benchmark/dataset mapping: ARES, ALCE, RAGTruth, RAG-QA Arena, CRAG, ClashEval, KILT, BEIR.
- Code/data verification table.
- Excluded/out-of-scope papers.
- Extended references.

Speaker-note style:

- Slide text should be English.
- Optional Chinese explanation can be added in notes for supervisor discussion.
- Keep white background, table/matrix-driven layout, and action-title slide headings.

## 13. Verification Checklist

- [x] No PPTX generated.
- [x] arXiv-only papers are not labeled as accepted conference papers.
- [x] Workshop/demo/Findings/applied-track/out-of-scope papers are explicitly labeled.
- [x] Candidate pool preserves source URLs and provenance notes.
- [x] Direct Core papers are based on official proceedings, ACL Anthology, OpenReview, NeurIPS, SIGIR, or KDD pages.
- [x] SIGIR/KDD papers verified only from official program pages are marked program-verified; detail pages not opened.
- [x] Code links are not called fully verified unless matched on official page and still marked as not deeply inspected where appropriate.
- [x] Gap matrix separates verified support from weak/uncertain support.
- [x] Paper-level idea seeds allow no-idea decisions.
- [x] Too-complete benchmark/framework papers are not forced into weak ideas.
- [ ] Not publication-ready; requires full PDF reading, code repository inspection, and source re-verification before academic use.
- [ ] Post-audit downgrades were applied; keep this stricter evidence labeling if the demo is published as an example.

## 14. What Could Not Be Fully Verified

- Detailed ACM Digital Library pages were not opened for every SIGIR/KDD paper; official SIGIR/KDD program pages were used for acceptance evidence.
- Code repositories were not deeply inspected; many code/data links are therefore "listed" or "not deeply inspected," not fully reproducibility-verified.
- WWW/The Web Conference 2021-2025 did not yield many direct, verified RAG reliability papers in this controlled pass; I did not pad the candidate pool with weak matches.
- 2026 accepted/future Web Conference material exists online, but because the conference is after the current date, it was not used as core evidence.
- This run did not perform full PDF-level paper-card extraction for every candidate.
- Citation counts were intentionally not used.

## 15. Source Links Used

- ACL Anthology: https://aclanthology.org/
- ARES: https://aclanthology.org/2024.naacl-long.20/
- ALCE: https://aclanthology.org/2023.emnlp-main.398/
- RAGTruth: https://aclanthology.org/2024.acl-long.585/
- TRAQ: https://aclanthology.org/2024.naacl-long.210/
- RAG-QA Arena: https://aclanthology.org/2024.emnlp-main.249/
- REPLUG: https://aclanthology.org/2024.naacl-long.463/
- INFO-RAG: https://aclanthology.org/2024.acl-long.9/
- SEER: https://aclanthology.org/2024.emnlp-main.178/
- IRCoT: https://aclanthology.org/2023.acl-long.557/
- KILT: https://aclanthology.org/2021.naacl-main.200/
- Self-RAG: https://openreview.net/forum?id=hSyW5go0v8
- RECOMP: https://openreview.net/forum?id=mlJLVigNHp
- Retrieval meets Long Context LLMs: https://openreview.net/forum?id=xw5nxFWMlo
- RankRAG: https://proceedings.neurips.cc/paper_files/paper/2024/hash/db93ccb6cf392f352570dd5af0a223d3-Abstract-Conference.html
- CRAG: https://proceedings.neurips.cc/paper_files/paper/2024/hash/1435d2d0fca85a84d83ddcb754f58c29-Abstract-Datasets_and_Benchmarks_Track.html
- ClashEval: https://proceedings.neurips.cc/paper_files/paper/2024/hash/3aa291abc426d7a29fb08418c1244177-Abstract-Datasets_and_Benchmarks_Track.html
- SIGIR 2024 proceedings: https://sigir-2024.github.io/proceedings.html
- KDD 2024 research track: https://kdd2024.kdd.org/research-track-papers/
- KDD 2024 ADS track: https://kdd2024.kdd.org/applied-data-science-track-papers/
- ICML 2022 RETRO page: https://icml.cc/virtual/2022/poster/17479
- BEIR OpenReview: https://openreview.net/forum?id=wCu6T5xFjeJ
