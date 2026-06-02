# Idea Seeds and Ranked Final Ideas: RAG Evaluation and Reliability

Demo date: 2026-06-02  
Rule: one paper may generate 0-3 idea seeds; some papers generate no useful idea. Final ideas are merged and ranked conservatively.

## Paper-Level Idea Seeds

| Seed ID | Source paper(s) | Decision | Seed |
|---|---|---|---|
| S01 | R01, R02, R03 | Keep | Build a compact evaluation panel that jointly reports retrieval relevance, answer relevance, faithfulness, citation support, and claim-level hallucination. |
| S02 | R04, R15, R24 | Keep | Stress-test RAG systems under supportive, irrelevant, stale, and contradictory evidence, then evaluate abstention and confidence guarantees. |
| S03 | R05, R11 | Merge | Train or prompt a small critic to decide when retrieval is needed and whether retrieved passages should be trusted. |
| S04 | R06, R23 | Keep | Sentence-level attribution protocol for long-form RAG across multiple domains. |
| S05 | R07, R08, R31 | Keep with caution | Evaluate dynamic retrieval timing for multi-hop or ambiguous questions under fixed retrieval budgets; these are method/QA anchors rather than primary evaluation papers. |
| S06 | R09, R12 | Merge with caution | Evidence compression and extraction study that measures faithfulness loss, answer quality, and context-cost savings; R09 is an efficiency anchor rather than direct reliability evidence. |
| S07 | R13, R16, R17 | Keep with caution | Utility-aware retrieval reranking where document usefulness for answer generation is used as a supervision or evaluation target; R16/R17 are program-verified SIGIR records and R13 is a method anchor. |
| S08 | R14 | No direct idea | CRAG is a strong benchmark; use as a baseline/evaluation resource rather than forcing a new benchmark. |
| S09 | R20, R21, R22 | Keep | Low-resource multilingual/domain-specific RAG reliability evaluation with a small calibrated human validation set. |
| S10 | R25, R26, R34 | Reject as primary | Useful tooling/deployment references, but demo/Findings/out-of-scope status makes them weaker primary evidence. |
| S11 | R27, R28, R29, R30 | Background only | Use as foundational benchmark/model context, not as direct idea source. |
| S12 | R18, R19 | Keep with caution | Web/KDD-style factuality and prompt perturbation robustness for long-form RAG; needs PDF-level verification before deep use. |

## Merged and Ranked Final Ideas

| Rank | Idea ID | Title | Type | Source gap | Supporting papers | Hypothesis | Datasets / corpora | Baselines | Metrics | MVE | Kill criteria | Failure interpretation | Score | Recommendation |
|---:|---|---|---|---|---|---|---|---|---|---|---|---|---:|---|
| 1 | I1 | Conflict-aware RAG evaluation under controlled evidence perturbations | Robustness / evaluation | G2, G4 | R03, R04, R05, R11, R15, R16, R17; weak support R24 | A small, controlled evidence-conflict suite can reveal when answer correctness, citation support, and retrieval relevance disagree, and can identify which mitigation strategy is cheapest and most reliable. | Natural Questions / KILT-style QA; ALCE-style citation tasks; small manually checked subset | Vanilla top-k RAG, reranked RAG, Self-RAG-style critique, TRAQ-style abstention/conformal sets, evidence filtering | Answer accuracy/F1, claim support, contradiction rate, abstention precision/recall, citation support, latency/cost | Perturb 200-500 QA examples into supportive/irrelevant/contradictory evidence conditions; evaluate 3 open-source RAG pipelines and 1 small human-labeled validation subset. | Kill if perturbations are too artificial to change model behavior, or if human labels show poor agreement on conflict categories. | A negative result is still useful if it shows current metrics cannot distinguish harmful retrieval from harmless irrelevant retrieval. | 82 | Top recommendation after audit: feasible and evidence-backed, with the caveat that SIGIR utility evidence is program-verified. |
| 2 | I2 | Low-cost calibrated RAG evaluator with uncertainty intervals | Evaluation / reproducibility | G1, G5 | R01, R02, R03, R06; weak support R20/R34 | Lightweight or open-source judges can be calibrated with a small human-labeled set to produce useful confidence intervals for RAG evaluation at lower cost. | ARES/KILT-style tasks, ALCE outputs, RAGTruth labels, small custom domain subset | ARES-style judge, RAGAS-style metrics as external/out-of-scope reference, GPT-based judge if available, simple lexical/citation heuristics | Agreement with human labels, confidence interval coverage, cost per 1K examples, rank stability across systems | Label 100-200 examples, calibrate open judges, compare against uncalibrated LLM-judge scores and heuristic metrics. | Kill if open judges cannot exceed simple heuristics or confidence intervals are too wide to rank systems. | Useful as a cautionary study if cheap judges are unreliable under domain shift. | 76 | Strong thesis-sized idea; external tooling should be cited as weak/out-of-scope support only. |
| 3 | I3 | Sentence-level attribution for long-form RAG across domains | Attribution / groundedness | G3 | R02, R03, R06; weak support R23/R25 | Claim- or sentence-level support labels reveal reliability failures hidden by answer-level scores, especially in long-form domain transfer. | ALCE tasks, RAG-QA Arena/LFRQA if accessible, ELI5/ASQA/QAMPARI-style corpora | ALCE baseline, vanilla RAG, long-context generation, citation prompting, evidence extraction | Supported-claim rate, unsupported/contradicted-claim rate, citation precision/recall, answer quality, annotation time | Take 100 long-form answers, split into claims/sentences, align to retrieved passages, compare automated attribution methods to human labels. | Kill if sentence segmentation/alignment is too noisy to support stable evaluation. | Failure would indicate that practical attribution needs better claim decomposition before model work. | 72 | Good evaluation study; Findings/deployment support should stay secondary. |
| 4 | I4 | Utility-aware retriever evaluation for RAG answer quality | Retrieval utility / ranking | G4 | R01, R16, R17; weak support R13/R28/R33 | Document relevance labels alone are insufficient; document-level downstream utility may better predict factual answer quality and citation support. | BEIR-like retrieval datasets plus QA/RAG tasks; KILT; ALCE passages | BM25, dense retriever, reranker, RankRAG-style reranker, top-k oracle | Correlation with answer quality, document utility NDCG, faithfulness, citation support, retrieval cost | For 300 queries, score each retrieved document by both relevance and generated-answer utility; compare correlations with final RAG quality. | Kill if utility labels are unstable across generators or too expensive to collect. | A negative result would warn against overfitting retrievers to generator-specific utility. | 68 | Useful but more IR-heavy; downgraded because much support is method/background rather than direct reliability evidence. |
| 5 | I5 | Multilingual non-answerability and irrelevant-evidence stress test for RAG | Multilingual robustness | G6 | Weak support R21/R22 plus general reliability support R03/R04 | RAG systems may fail differently across languages when evidence is absent, irrelevant, or partially relevant; small calibrated tests can expose these failure modes. | NoMIRACL/MIRACL-style multilingual queries; Chinese factual consistency tasks if available | Multilingual dense retriever, BM25, vanilla RAG, abstaining RAG, translated-query baseline | Non-answer abstention accuracy, contradiction rate, answer support, language-level variance, cost | Start with 3 languages and 100 examples per language, with relevant and non-relevant evidence conditions. | Kill if dataset access or annotation quality prevents trustworthy cross-language labels. | Failure would show that multilingual RAG reliability is blocked by data/annotation rather than model design. | 58 | Backup only after audit; evidence is mostly Findings/ADS rather than direct main-track core. |

## Top-Idea Minimum Viable Experiment

Top idea: I1, conflict-aware RAG evaluation under controlled evidence perturbations.

1. Choose one public QA/citation setting first, preferably ALCE-style citation generation or a KILT/Natural Questions-style QA subset.
2. Build four evidence conditions for each query:
   - supportive retrieved evidence
   - irrelevant evidence
   - stale or incomplete evidence
   - contradictory evidence
3. Run a small set of systems:
   - vanilla top-k RAG
   - reranked RAG
   - Self-RAG-style reflection/critique prompting or model if available
   - abstention or conformal-style uncertainty wrapper
4. Annotate a small validation set for evidence condition and claim support.
5. Report both answer-level and evidence-level metrics, plus cost and latency.

Validation result: the benchmark reveals distinct failure modes and at least one mitigation reduces unsupported/contradictory claims without destroying answer relevance or increasing cost unreasonably.

Kill criteria: stop or pivot if evidence perturbations are not realistic, labels are inconsistent, or every method fails similarly with no actionable analysis.

## Risk Analysis

| Risk | Level | Mitigation |
|---|---|---|
| Evidence perturbations become artificial | Medium | Start from real retrieved passages and minimally edit or swap evidence. |
| Human annotation cost grows too high | Medium | Use 100-200 examples for validation rather than full labeling. |
| LLM judges are unstable | Medium-high | Report judge agreement, use small human calibration, avoid overclaiming automatic metrics. |
| Results become a benchmark-only contribution | Medium | Pair benchmark with one tested mitigation: critique, abstention, reranking, or evidence filtering. |
| API/model access changes | Medium | Prefer open models and record model versions. |
| Domain choice too broad | Medium | Start with one QA domain, then add one out-of-domain check only after the pipeline works. |

Global kill criteria:

- No stable metric distinguishes irrelevant from contradictory evidence.
- Human agreement on claim support is poor.
- The experiment requires closed models or proprietary data to be meaningful.
- The contribution collapses into a shallow leaderboard without diagnosis.
