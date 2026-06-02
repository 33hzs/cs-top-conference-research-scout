# Uncertainty Policy

Use explicit labels:

- Verified: confirmed by official or trusted source.
- Partially verified: title/authors match, but venue/type/code/status needs more confirmation.
- Unverified: found only through low-priority or indirect sources.
- Conflicting: sources disagree.
- Inferred: plausible from context but not directly stated.

Do not hide uncertainty. Put uncertainty in the candidate table, gap matrix, idea matrix, and final report.

## Adapter-Specific Uncertainty

- DBLP metadata without official proceedings context is partially verified, not full acceptance proof.
- ACL Findings/demo pages are verified for paper type but not main-conference status.
- OpenReview records without explicit accepted/poster/oral/spotlight status are uncertain.
- CVF pages outside clear CVPR/ICCV/ECCV main proceedings context are uncertain.
- arXiv records are preprint-only and cannot verify accepted status.
- Adapter failures should add warnings or provenance notes while preserving input records.
