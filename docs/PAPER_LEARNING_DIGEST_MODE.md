# Paper-Centric Deep Learning Digest Mode

## Purpose

Paper-Centric Deep Learning Digest Mode helps users learn a research direction paper by paper. It is designed for methodology understanding, real main-figure learning, figure-design sense, method taxonomy, paper-to-gap mapping, and idea inspiration.

Use this mode when the user wants to understand how a field works, not only to find publishable research gaps.

This mode strengthens the existing Paper-Centric Learning Digest Mode. Research Scout Mode and One-Step Research-to-PPT Mode remain unchanged.

## When To Use

Use this mode when the user asks to:

- learn a research direction;
- summarize core papers one by one;
- understand methodology and model design;
- analyze the main figure or method diagram of each selected paper;
- compare methods across papers;
- build method taxonomy and figure-design intuition;
- map papers to gaps and idea inspiration;
- prepare learning notes, reading group slides, or a teaching-oriented PPT outline.

## Difference From Research Scout Mode

| Mode | Main goal | Default organization | Typical deliverable |
|---|---|---|---|
| Research Scout Mode | Find gaps and feasible ideas | cluster/gap/idea-driven | research report + supervisor pitch outline |
| One-Step Research-to-PPT Mode | End-to-end scout from topic to report/PPT outline | topic-to-deliverable workflow | candidate papers, gaps, ideas, report, PPT outline |
| Paper-Centric Deep Learning Digest Mode | Learn papers deeply and build methodology / figure-design intuition | selected papers first, then taxonomy/gaps/ideas | deep learning digest, method cards, figure source table, reading PPT outline |

## Default Language Policy

- Use Chinese for main explanations when the user requests Chinese learning material.
- Keep paper titles in original English.
- Keep professional terms in English where appropriate, such as `knowledge distillation`, `logits`, `feature maps`, `calibration`, `KL divergence`, `ECE`, `NLL`, and `teacher-student mismatch`.
- At first mention, important terms may use a Chinese explanation plus the English term.
- Venue names remain abbreviations, such as `CVPR 2024`, `ICLR 2024`, and `NeurIPS 2023`.

## User-Facing Naming Policy

- Do not use `P01`, `P02`, `G01`, `I01`, or similar IDs as primary visible labels.
- Use full paper titles as primary paper identifiers.
- Tables may include a simple numeric order column, but each row must include the full paper title.
- Research gaps and ideas must use natural-language names, not `G01/G02/I01/I02`.
- Supporting papers for gaps and ideas must include full paper titles, venue/year, and links.

## Search And Coverage Policy

- Perform comprehensive coverage within the user-specified venues, years, and trusted sources.
- Do not claim absolute completeness. Use wording such as: "comprehensive within checked official/trusted sources."
- Output a coverage checklist: venue, year, source, search method, and status.
- Output possible missing-source risks.
- Do not fabricate papers, links, venues, years, code repositories, figures, captions, datasets, metrics, or results.

The source coverage checklist must be visible in the final digest, not hidden in internal notes.

## Paper Selection Defaults

- Candidate pool: 30-50 papers when feasible.
- Selected/core papers: default 10-15, expandable to 20 if enough verified high-quality papers exist.
- If fewer than 10 selected papers exist, explain why and do not fabricate.
- Selected papers require deeper reading and figure work.
- Candidate papers require true source verification and meaningful one-line analysis, but not figure extraction by default.

## Selected Paper Requirements

For each selected paper, include:

- full title;
- authors;
- venue/year;
- paper type;
- official paper link;
- PDF link;
- code/project link if available;
- verification status;
- problem addressed;
- method in 1-2 sentences;
- detailed methodology explanation;
- true main figure image if available;
- figure number;
- original caption;
- figure source link / PDF link / page;
- explanation of what the figure shows;
- analysis of how the authors designed the figure;
- how a student could learn from or redraw the figure;
- main innovation;
- experiments, datasets, baselines, metrics, and main results if verified;
- limitations;
- reusable ideas;
- writing/figure-design patterns;
- uncertainty notes.

Use `templates/paper_method_card.md`, `templates/main_figure_analysis_card.md`, and `templates/figure_source_table.md`.

## Candidate Paper Requirements

For each candidate paper, include:

- full title;
- authors;
- venue/year;
- paper type;
- official link;
- PDF link if available;
- code/project link if available;
- method family;
- method in one sentence;
- why it is candidate rather than selected;
- selection priority;
- verification status;
- source uncertainty;
- lightweight GitHub/code status if available.

Use `templates/candidate_paper_list.md`.

## GitHub / Code Checking Policy

Code checking is light inspection only:

- Check whether an official GitHub/project page exists.
- Check README presence.
- Check training/evaluation instructions if visible.
- Check requirements/environment files if visible.
- Check last update, stars, and issues only as weak signals if easy.
- Do not run code.
- Do not download large models or datasets.
- Do not make code availability an absolute requirement.

A high-value method without code can remain selected, but mark: high method value, low reproducibility. A paper with no code or poor code can be downgraded if reproducibility is important for the user's goal.

## Figure Policy

- Selected papers should include at least one true main figure when available.
- If multiple figures are central, include up to 2-3.
- Every embedded figure must include figure number, original caption, and source.
- If image extraction fails, include figure number, caption, source, and "not embedded reason."
- Candidate papers do not need figure extraction by default.
- Main figure analysis must be based on an official PDF, official paper page, or user-provided figure.
- If not inspected, mark clearly as `not inspected`.
- Do not fabricate figure details.
- Materials containing paper figures should stay local in `research_runs/` and should not be committed to GitHub.

## Default Output Order

1. Short scope and coverage summary.
2. Selected paper list.
3. Selected papers one by one, paper-first.
4. Candidate paper list and method classification.
5. Method taxonomy.
6. Paper-to-gap matrix.
7. Research gap summary table.
8. Ranked idea inspiration table.
9. Short minimum experiment suggestions.
10. Source coverage, uncertainty, and verification checklist.

## Gap Policy

- Provide both gap-centric and paper-centric views.
- Gaps must be natural-language titles, not `G01/G02`.
- Each gap should list supporting paper full titles, venue/year, and links.
- Separate author-stated limitations from inferred gaps.
- Mark gap strength: strong, moderate, weak, exploratory.
- Do not force weak gaps.

Use `templates/paper_to_gap_matrix.md` and `templates/gap_evidence_matrix.md`.

## Idea Policy

- Ideas must use natural-language titles, not `I01/I02`.
- Each idea must include supporting paper full titles and links.
- Explain which paper observations led to the idea.
- Explain feasibility.
- Explain why it is not just a minor tweak.
- Give a short minimum experiment suggestion.
- Explain failure risk.
- Ideas appear after the paper-by-paper section, not before.

Use `templates/ideas_with_paper_links.md`.

## Output Format Policy

Default staged workflow:

1. Markdown deep learning digest first.
2. PDF and/or PPTX only after Markdown approval.

Local-only figure-embedded outputs should remain under `research_runs/`. Do not add figure-embedded outputs to GitHub.

## Expected Files For A Deep Learning Digest Run

Suggested local output files:

- `deep_learning_digest_report.md`
- `selected_paper_method_cards.md`
- `candidate_paper_list.md`
- `figure_source_table.md`
- `method_taxonomy_table.md`
- `paper_to_gap_matrix.md`
- `gap_evidence_matrix.md`
- `ideas_with_paper_links.md`
- `source_coverage_checklist.md`
- `learning_deck_outline.md`

## PPT / PDF Output Guidance

Learning-oriented PPTs should teach the field, not only pitch a project.

Suggested structure:

1. topic and learning goal;
2. coverage checklist and paper selection;
3. method taxonomy;
4. selected papers one by one;
5. representative main figure analysis;
6. figure-design patterns;
7. candidate-paper method map;
8. paper-to-gap matrix;
9. gap summary;
10. idea inspiration table;
11. minimum experiment suggestions;
12. reading checklist and next steps.

PPTX or PDF should only be generated when a PPTX/PDF-capable tool is available and the user explicitly requests it after Markdown review.

## Cautions

- Main figure analysis requires official PDF, official paper page, or user-provided figure inspection.
- Methodology analysis is weaker if only title/abstract metadata was inspected.
- Candidate papers do not need figure extraction, but they still need source verification.
- Mark uninspected figures and unverified method details clearly.
- Do not claim publication-grade correctness.
- Do not treat arXiv-only papers as accepted conference papers.
