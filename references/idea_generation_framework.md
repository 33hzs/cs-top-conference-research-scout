# Idea Generation Framework

Generate paper-level idea seeds first, then merge them into final topic-level ideas.

## Rules

- A single paper may generate 0-3 idea seeds.
- Some papers should generate no idea.
- Do not force one idea per paper.
- Generate no idea when the paper is peripheral, unverified, too complete, impossible to evaluate, or lacks a useful extension path.
- Prefer 3-5 strong final ideas over many weak ideas.
- Every idea needs a clear hypothesis, literature evidence, baselines, metrics, dataset path, compute plan, and kill criteria.
- Merge and deduplicate paper-level seeds before presenting final topic-level ideas.

## Idea Types

- Incremental extension
- Cross-domain transfer
- Efficiency / lightweight modeling
- Robustness / generalization
- Benchmark / evaluation protocol
- Dataset / data-centric improvement
- Method unification
- Ablation / negative-result study
- Application-driven adaptation
- Tooling / reproducibility contribution
- Agent / AI coding / tool-use idea
- Biomedical / medical imaging adaptation
- Time-series / spatiotemporal prediction adaptation

## Reject Weak Ideas

Reject ideas that are superficial combinations of buzzwords, lack a testable hypothesis, need unavailable data, require excessive compute, have no clear baseline, are already solved, cannot be evaluated cleanly, are too broad, or depend on unverifiable claims.

## Merge and Deduplicate

After seed generation:

1. Group seeds with the same source gap, hypothesis, dataset, or evaluation protocol.
2. Merge overlapping seeds into one stronger idea.
3. Preserve source seed IDs and supporting papers.
4. Reject duplicate ideas that add no new hypothesis or experiment.
5. Rank only merged final ideas, not raw seeds.

## Failure Interpretation and Kill Criteria

Every final idea must include:

- Possible failure result: plausible negative outcome.
- Failure interpretation: what that outcome teaches.
- Kill criteria: objective result that stops the idea.
- Pivot criteria: what result would redirect the idea instead of killing it.
- First experiment: the smallest test that can produce the above evidence.

## Final Idea Schema

Idea ID, title, type, hypothesis, source gap, supporting papers, novelty claim, why non-trivial, dataset requirement, candidate datasets, baselines, metrics, ablations, implementation difficulty, GPU/compute cost, coding effort, expected contribution, risks, possible failure results, kill criteria, minimum viable experiment, 1-week/1-month/3-month timeline, publication target, overall score, recommendation status.

## Synthetic Placeholder Examples

These examples are synthetic placeholders only.

| Seed ID | Source paper | Decision | Reason |
|---|---|---|---|
| S-SYN-01 | P-SYN-01 | Keep | Testable hypothesis, public dataset, clear baselines. |
| S-SYN-02 | P-SYN-02 | Merge | Same hypothesis as S-SYN-01 with a different evaluation setting. |
| S-SYN-03 | P-SYN-03 | Reject | Requires unavailable private data and has no clean baseline. |
| S-SYN-04 | P-SYN-04 | No idea | Paper already evaluates the obvious extensions and is too complete for this scope. |
