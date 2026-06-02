# Citation and Verification Policy

- Verify accepted venue status from official proceedings, DBLP, OpenReview, CVF, ACL Anthology, or another trusted source.
- Record source URLs for every paper.
- Do not invent citations, metrics, links, datasets, code repositories, or author claims.
- Treat arXiv as a preprint source unless accepted venue is independently verified.
- Never label an arXiv-only paper as "accepted", "main conference", "oral", "spotlight", or "poster" unless that status is verified from an official or trusted source.
- Distinguish paper type explicitly: main conference, workshop, journal, arXiv preprint, submitted-not-accepted, poster, oral, spotlight, survey, dataset/benchmark, or system/tool.
- Keep source provenance for every major claim.
- If code or project pages are found, verify that they correspond to the paper, not merely a similarly named project.
- Mark GitHub/code links as `unverified` until the repository title/authors/paper link, README citation, release, or official project page confirms the match.
- Mark citation counts as date-stamped and weak.
- v0.3.0-pre adapters preserve provenance but do not replace human verification.
- DBLP adapter output is bibliographic metadata verification, not code or full paper-content verification.
- arXiv adapter output is always preprint-only or supplementary.
- Semantic Scholar/OpenAlex are not implemented in v0.3.0-pre and must not be used as acceptance-verification sources.

## Minimum Paper Provenance

Each paper record should include source name, source URL, retrieval date, official URL when available, arXiv URL when available, code URL when available, verified fields, uncertain fields, and verification status.
