# Live Source Adapter Policy

v0.3.0-pre adds optional no-key adapters for DBLP, ACL Anthology, OpenReview, CVF, and arXiv. The planned final public target is v0.5.0, but the adapter trust boundaries remain the same.

Adapters are provenance helpers. They do not replace human verification, full paper reading, or source judgment.

## Scope

Implemented:

- DBLP
- ACL Anthology
- OpenReview
- CVF Open Access
- arXiv

Deferred:

- Semantic Scholar
- OpenAlex
- full-PDF reading
- code repository reproducibility inspection
- Zotero/BibTeX export
- PPTX generation

## Trust Rules

- DBLP verifies bibliographic metadata such as title, year, venue, and DBLP URL. It is partial verification when official proceedings context is ambiguous.
- ACL Anthology verifies ACL-family Anthology page metadata and paper type. Findings and demo papers must remain explicitly labeled.
- OpenReview verifies accepted/poster/oral/spotlight status only when explicit in visible status, decision, venue, or invitation context.
- CVF verifies accepted CVPR/ICCV/ECCV main proceedings only when page context is clearly main proceedings.
- arXiv verifies preprint metadata only and must never verify accepted conference status.

## Cache

Adapter cache lives under `.cache/source_adapters/`.

- Cache is optional.
- `--no-cache` disables reads and writes.
- `--refresh` bypasses existing cache and overwrites cache.
- Cache records include adapter version, query, request URL, retrieval time, and raw response.
- Cache must not store secrets.

## Failure Behavior

Adapters should fail softly:

- preserve input records
- return partial results where possible
- add warnings or provenance notes
- mark uncertainty instead of fabricating fields
- never silently upgrade acceptance status
