# PPT Structure Template

PPT is the presentation layer, not the core research process. Build it only after search, verification, screening, clustering, gap analysis, and idea ranking are coherent.

Default style: supervisor meeting, research idea pitch, literature review, white background, clean tables/matrices, evidence-driven action titles, minimal decoration, cited claims, speaker notes. Chinese explanation plus English slide text is allowed when useful: keep slide text concise in English, and place Chinese explanation in notes or presenter script when requested.

## Main Deck

1. Title / research topic
2. One-slide executive summary
3. Motivation: why this topic matters
4. Search scope, source strategy, and evidence hygiene
5. Literature taxonomy
6. Core paper clusters
7. Representative top papers
8. Candidate paper ranking and code availability table
9. Research gap evidence matrix
10. Top research idea 1
11. Top research idea 2
12. Top research idea 3
13. Idea comparison and recommendation
14. Minimum viable experiment plan
15. Risks, next steps, and references

## Backup Slides

- Core paper cards
- Additional candidate table
- Detailed gap evidence
- Dataset and benchmark summary
- GitHub/code availability table
- Extended references
- Source/provenance caution notes when adapter-enriched records were used

## Organization Rule

Default to cluster-by-cluster and gap-by-gap organization. Use one-paper-per-slide only when core paper count is small or the user requests it.

Main slides should be cluster-driven, gap-driven, and idea-driven. Put detailed paper-by-paper cards in backup slides unless a specific paper deserves a main-slide deep dive.

## Adapter-Aware Evidence Hygiene

When the outline uses adapter-enriched scored papers, include a concise evidence-hygiene summary instead of raw provenance dumps:

- Count verified, partially verified, uncertain, metadata-only, and preprint-only records.
- Count paper types such as main, Findings, demo, workshop, benchmark/system, metadata-only, and preprint when present.
- Visibly label arXiv/preprint-only records as supplementary rather than accepted conference evidence.
- Visibly label DBLP metadata-only or partially verified records as cautious bibliographic evidence.
- Keep ACL Findings/demo/workshop/non-main records separate from main-conference evidence.
- Keep uncertain records uncertain.

This is a presentation aid. It does not replace source verification, PDF reading, or human review.
