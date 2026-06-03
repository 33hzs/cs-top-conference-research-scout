# Example Prompt: Adapter-Assisted Literature Scout

## Purpose

Use this when you want optional DBLP, ACL Anthology, OpenReview, CVF, or arXiv provenance help while preserving evidence hygiene.

## When To Use

- You have a focused CS topic.
- You want source-provenance checks before scoring papers.
- You accept that adapters are helpers, not publication-grade verification.

## Prompt Text

```text
Use cs-top-conference-research-scout for an adapter-assisted literature scout.

Topic: [insert focused CS topic]
Venue scope: [insert venues]
Time window: [insert years]
Depth: standard review + idea-mining

Use optional adapters only for provenance help:
- DBLP for bibliographic metadata
- ACL Anthology for ACL-family paper type and page metadata
- OpenReview for explicit accepted/poster/oral/spotlight status
- CVF for clear CVPR/ICCV/ECCV main proceedings pages
- arXiv only for preprint support

Do not treat adapter output as publication-grade verification.
Do not treat arXiv-only records as accepted papers.
Preserve source_records, verified_fields, uncertain_fields, and acceptance_verification_status.

Output:
1. Research plan and source strategy
2. Candidate paper table with provenance
3. Candidate tiering
4. Cluster matrix
5. Gap Evidence Matrix
6. Idea seeds and ranked final ideas
7. Markdown report
8. Markdown PPT outline
9. Verification checklist
```

## Expected Output

A scoped research scout report with candidate paper provenance, uncertainty labels, gap evidence, ranked ideas, and a Markdown PPT outline.

## Safety / Verification Cautions

Adapters can fail, return partial results, or encounter ambiguous matches. Keep uncertainty visible and verify official pages manually before academic use.

