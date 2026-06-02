# Gap Analysis Framework

Research gaps must be evidence-grounded. Do not invent gaps just to create ideas.

## Gap Types

- Author-stated limitation
- Cross-paper contradiction
- Benchmark coverage gap
- Dataset bias / data limitation
- Generalization gap
- Robustness gap
- Efficiency / compute-cost gap
- Model complexity gap
- Real-world deployment gap
- Evaluation metric gap
- Reproducibility gap
- Domain adaptation gap
- Transferability gap
- Ablation missingness
- Negative result opportunity
- User-specific feasibility gap

## Gap Evidence Matrix Fields

- Gap ID
- Gap title
- Gap type
- Supporting papers
- Evidence summary
- Negative or contradictory evidence
- Why the gap remains unresolved
- Why the gap matters
- What existing papers already solved
- What is still missing
- Why this may not be a good idea
- Feasibility for the user
- Required datasets
- Possible baselines
- Minimum viable experiment
- Risk level
- Idea seeds
- Confidence score

## Evidence Standard

Prefer 2-3 supporting papers per gap. One-paper gaps are allowed only when the paper is highly relevant and the uncertainty is stated. Include contradictory evidence when a recent paper appears to solve the gap.

## Anti-Hallucination Rules

- Do not create a gap unless at least one source explicitly or indirectly supports it.
- Prefer gaps supported by 2-3 papers. If fewer than 2 papers support a gap, label it "low evidence" and explain why it is still worth tracking.
- Do not infer a gap from absence of evidence unless the search coverage is documented.
- Do not claim a gap is unsolved until checking whether recent papers, benchmarks, or code releases address it.
- Do not turn generic limitations such as "needs better accuracy" into research gaps without dataset, metric, method, or deployment specificity.
- Do not hide contradictory evidence. If a newer paper may solve the gap, include it and reduce confidence.
- Mark gaps based on unverified papers, arXiv-only claims, blog posts, or project pages as uncertain.

## Too Complete / Hard to Extend Handling

If a paper or cluster is too complete, too expensive, already solved, or impossible to evaluate cleanly, mark it as weak or rejected rather than forcing novelty.

Use `Too Complete / Hard to Extend` when:

- A paper already studies the obvious extension with strong ablations.
- The remaining improvement requires unavailable data, excessive compute, or proprietary systems.
- The open question is interesting but cannot be tested with the user's resources.
- The contribution would be only a superficial combination of existing methods.

## Minimum Viable Experiment Logic

For each gap, define the smallest experiment that can test whether the gap is real:

- Dataset: public or obtainable data needed for the first test.
- Baselines: at least one simple baseline and one strong recent baseline when possible.
- Metric: primary metric plus any robustness, efficiency, or calibration metric.
- Expected validating result: the minimum result that would justify continuing.
- Kill result: the result that would stop or redirect the idea.
- Compute budget: rough GPU/CPU/time requirement.
- Failure interpretation: what a negative result would mean.

## Synthetic Placeholder Examples

These examples are synthetic placeholders for format only. They are not real paper claims.

| Gap ID | Gap title | Supporting papers | Evidence summary | Negative evidence | MVE | Confidence |
|---|---|---|---|---|---|---:|
| G-SYN-01 | Synthetic models improve accuracy but not low-resource robustness | P-SYN-01; P-SYN-02; P-SYN-03 | Three placeholder papers report gains on standard benchmarks but omit low-data transfer tests. | P-SYN-04 reports a robustness evaluation that may partially address the issue. | Reproduce one public benchmark, add a low-data split, compare a simple baseline and the strongest available code baseline. | 0.62 |
| G-SYN-02 | Synthetic cluster is too complete to extend cheaply | P-SYN-05; P-SYN-06 | Placeholder papers already cover the obvious ablations, deployment tests, and dataset variants. | No cheap unresolved angle identified. | Do not start a new idea unless the user has a distinct dataset or resource advantage. | 0.80 |
