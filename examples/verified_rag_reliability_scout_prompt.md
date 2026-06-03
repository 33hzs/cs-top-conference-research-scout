# Example Prompt: Verified RAG Reliability Scout

## Purpose

Use this for a careful RAG evaluation or reliability scout that separates direct evidence from background, benchmark, demo, Findings, and preprint material.

## When To Use

- You are exploring RAG reliability, evaluation, factuality, citation support, retrieval failure, or answer faithfulness.
- You need idea-mining rather than a broad survey.
- You want a supervisor-meeting outline but not a PPTX.

## Prompt Text

```text
Use cs-top-conference-research-scout for a RAG evaluation and reliability scout.

Topic: RAG evaluation and retrieval-augmented generation reliability
Venue scope: SIGIR, ACL, EMNLP, NAACL, WWW / The Web Conference, KDD, ICLR, NeurIPS
Time window: 2021-2026
Depth: standard review + idea-mining
Include arXiv: yes, supplementary only
Prioritize code/data availability: yes, but mark code/data as unverified unless checked
Compute constraints: graduate-project feasible; no frontier LLM training
PPT: Markdown outline only; no PPTX

Separate:
- direct core RAG evaluation/reliability papers
- benchmark/core anchors
- retrieval-only background
- general factuality background
- Findings/demo/applied-track records
- arXiv-only preprints

Do not force every paper to generate an idea.
Do not overstate benchmark-only ideas.
Use weak or uncertain papers only as secondary support.

Output the full research scout report, Gap Evidence Matrix, 3-5 ranked ideas, top idea MVE, kill criteria, and 15-slide supervisor-meeting outline.
```

## Expected Output

A gap-driven RAG reliability scout with direct-core papers separated from anchors and weak support.

## Safety / Verification Cautions

Findings, demos, applied-track papers, and arXiv-only preprints must remain labeled. Benchmark papers can be anchors, but they are not automatically method papers.

