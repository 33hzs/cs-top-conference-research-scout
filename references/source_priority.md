# Source Priority

Prefer sources in this order:

1. Official conference proceedings
2. DBLP
3. OpenReview
4. CVF Open Access
5. ACL Anthology
6. Semantic Scholar
7. OpenAlex
8. arXiv
9. Papers with Code
10. GitHub
11. Hugging Face Papers / Models / Datasets
12. Project pages and author pages

Use lower-priority sources to enrich records, not to override official acceptance status without evidence.

## Paper Status Rules

- Official proceedings, OpenReview venue/status pages, CVF, and ACL Anthology can verify accepted venue status when the page context is explicit.
- DBLP can verify bibliographic venue/year/title metadata, but should be treated as partial verification when official proceedings context is ambiguous.
- arXiv can verify a preprint exists; it cannot by itself verify top-conference acceptance.
- Papers with Code, GitHub, Hugging Face, project pages, and author pages can suggest code/data links, but those links remain unverified until matched to the paper.
- Poster, oral, and spotlight status must be verified from official conference programs or proceedings.
- Workshop and main-conference papers must not be mixed. Keep the paper type field explicit.
- Survey, dataset/benchmark, and system/tool papers can be useful but should be categorized separately from method papers.

## Provenance Fields

Every record should keep: source name, source URL, retrieval date, official URL, arXiv URL, code URL, verified fields, uncertain fields, verification status, and notes.

## API Policy

API keys are optional. Do not require paid keys. If APIs are unavailable, use browser search, official pages, public proceedings, and manual search instructions.

## v0.3.0-pre Adapter Scope

Implemented optional adapters: DBLP, ACL Anthology, OpenReview, CVF, and arXiv.

Deferred adapters: Semantic Scholar and OpenAlex. They remain enrichment-only future roadmap items and must not be used as acceptance verification in v0.3.0-pre.
