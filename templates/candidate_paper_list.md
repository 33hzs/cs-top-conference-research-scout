# Candidate Paper List

Candidate papers require true source verification and meaningful lightweight analysis. They do not require figure extraction by default.

Every record must have one role:

- selected core;
- candidate;
- background anchor;
- excluded boundary;
- unresolved source row.

Rows without a real title or venue/year must not enter the candidate table. Move them to unresolved notes.

| No. | Full title | Venue/year | Role | Official link | PDF link | Code/project link | Method family | 中文方法概括 | Verification note |
|---:|---|---|---|---|---|---|---|---|---|
| 1 |  |  | selected core / candidate / background anchor / excluded boundary |  | PDF: not captured in this run | Code: not checked deeply |  |  |  |

PDF link policy:

- Use an actual PDF link when available from official pages, OpenReview, CVF, AAAI, NeurIPS, PMLR, arXiv, or another trusted source.
- If a real PDF link is not captured, write `PDF: not captured in this run`.
- Do not leave a bare `PDF` token.

Code/project status options:

- `Code: GitHub found - README visible`
- `Code: GitHub found - README not confirmed`
- `Code: project page found`
- `Code: paper claims release, link not captured`
- `Code: GitHub page found, but implementation not confirmed`
- `Code: not found in this run`
- `Code: not checked deeply`

Do not show machine-style labels such as `code_not_found_on_official_page_or_existing_record`, `not_checked`, `light_checked_readme_visible`, `code_link_found_but_readme_not_confirmed`, or `unverified`.
