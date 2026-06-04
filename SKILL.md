---
name: cs-top-conference-research-scout
description: Computer science research scouting skill for top-tier conference literature search, source verification, candidate paper screening, layered paper reading, paper clustering, evidence-grounded gap analysis, feasible research idea generation and ranking, supervisor-meeting reports, academic slide outlines, and optional PPTX planning. Use when the user asks for CS top-conference paper search, literature review, research gaps, research ideas, idea ranking, thesis proposal scouting, supervisor meeting reports, or PPT/PPTX generation based on CS literature.
---

# CS Top Conference Research Scout

Use this skill to scout computer science literature from top venues, verify paper status, diagnose research gaps, and turn the evidence into feasible research ideas and an academic presentation outline.

## Execution Rules

- Ask clarifying questions before deep execution when the topic, venue scope, time window, output depth, or inclusion rules are missing.
- If scope is sufficient, proceed with defaults: recent 5 years, 30-50 candidates, about 10 core papers, main conference papers preferred, arXiv supplementary only, output report plus PPT outline.
- For deep research tasks, first state a short research plan, assumptions, source priorities, and verification strategy.
- For presentation tasks, generate the Markdown outline first. Generate PPTX only if the user explicitly requests it or approves the outline and a PPTX-capable tool is available.
- Never run broad live searches without a topic and at least a rough area/task/method/dataset direction.
- Treat optional adapters as provenance helpers, not publication-grade verification or full literature-search automation.

## Clarify Scope

Ask only the questions needed to proceed:

1. Research topic or direction
2. Target venues or default top-CS scope
3. Time window
4. Desired depth: quick scout, standard review, or deep idea-mining
5. Include arXiv-only papers?
6. Prioritize code/data availability?
7. Compute/resource constraints?
8. Output type: report, PPT outline, PPTX, or all

## Core Workflow

1. Clarify scope and defaults.
2. Expand keywords by task, method, dataset, domain, and synonyms.
3. Search sources in priority order: official proceedings, DBLP, OpenReview, CVF, ACL Anthology, Semantic Scholar, OpenAlex, arXiv, Papers with Code, GitHub, Hugging Face, project/author pages. In v0.5.0, optional adapters exist only for DBLP, ACL Anthology, OpenReview, CVF, and arXiv.
4. Build a candidate pool with provenance for every record.
5. Verify venue and paper type. Do not treat arXiv-only work as an accepted top-conference paper without independent confirmation.
6. Normalize records into the candidate table schema.
7. Screen and score papers using the 100-point rubric.
8. Select core papers and explain selection.
9. Read papers in layers: scan all candidates, standard-read core papers, deep-read only the most important papers.
10. Cluster papers by task, method family, dataset, evaluation setting, motivation, limitation type, reproducibility, and idea type.
11. Build a Gap Evidence Matrix. Support each gap with 2-3 papers whenever possible and include contradictory evidence.
12. Generate 0-3 paper-level idea seeds per paper; allow zero useful ideas.
13. Merge, deduplicate, score, and rank topic-level research ideas.
14. Produce the final research report.
15. Produce an academic PPT outline with action titles, citations, speaker notes, and backup slides.
16. Optionally generate PPTX after outline approval.

## One-Step Research-to-PPT Mode

Use one-step mode when the user provides a research topic or direction and asks for a full research scout, literature-to-idea workflow, report, or PPT outline in a single request.

- If the user provides topic plus rough scope, proceed without excessive questioning.
- Ask clarification only for blocking ambiguity, such as no usable topic, impossible venue/time scope, or unclear output safety constraints.
- Use defaults when details are missing: recent 5 years, default top-CS venue scope, 30-50 candidate papers when feasible, at least 10 core papers when enough verified and relevant papers exist, arXiv supplementary only, and Markdown report plus supervisor-meeting PPT outline.
- If fewer than 10 verified highly relevant papers exist, report the shortage and use verified direct plus adjacent/foundational papers instead of fabricating papers.
- Preserve source provenance, paper type, acceptance verification status, verified fields, uncertain fields, and notes.
- Do not fabricate papers, links, datasets, metrics, GitHub repositories, code availability, or results.
- Keep arXiv-only records as `preprint_only` or supplementary evidence unless accepted status is independently verified.
- Generate 3-5 ranked research ideas when the evidence supports them; produce fewer strong ideas when the evidence is thin.
- Produce PPTX only when PPTX-capable tooling exists and the user explicitly requests or approves PPTX generation.
- Treat the output as controlled research scouting, not a publication-ready literature review.

## Paper-Centric Learning Digest Mode

Use this mode when the user asks to learn, study, summarize, or teach a research direction rather than only find gaps or generate project ideas.

Treat this as Paper-Centric Deep Learning Digest Mode when the user wants methodology learning, real main-figure learning, main figure design, figure-design sense, method taxonomy, paper-to-gap mapping, or idea inspiration.

- Preserve Research Scout Mode and One-Step Research-to-PPT Mode behavior. Learning Digest Mode is an additional learning-oriented mode, not a replacement.
- Default to paper-first organization: short scope and coverage summary, selected paper list, selected papers one by one, candidate list, method taxonomy, paper-to-gap matrix, gap summary, idea inspiration, minimum experiment suggestions, then source coverage and uncertainty checklist.
- Language policy: when the user requests Chinese learning material, write the main explanation in Chinese; keep paper titles in original English; keep technical terms in English where appropriate, such as `knowledge distillation`, `logits`, `feature maps`, `calibration`, `KL divergence`, `ECE`, `NLL`, and `teacher-student mismatch`; venue names remain abbreviations.
- User-facing naming policy: do not use `P01/P02/G01/I01` as primary visible labels. Use full paper titles as primary identifiers. Tables may include simple numeric order, but every paper row must include full paper title. Gaps and ideas use natural-language names.
- Search coverage policy: perform comprehensive coverage within the user-specified venues, years, and trusted sources, but do not claim absolute completeness. Use wording such as "comprehensive within checked official/trusted sources." Output a venue/year/source coverage checklist and possible missing-source risks.
- Selection defaults: build 30-50 candidates when feasible; select 10-15 papers by default, expandable to 20 when enough verified high-quality papers exist. If fewer than 10 selected papers exist, explain why and do not fabricate.
- Selected-vs-candidate distinction: selected papers require deeper reading, methodology explanation, figure source/caption work, limitations, reusable ideas, and uncertainty notes. Candidate papers require verified source metadata and meaningful one-sentence method classification, but no figure extraction by default.
- For each selected paper, include full title, authors, venue/year, paper type, official link, PDF link, code/project link if available, verification status, problem, method in 1-2 sentences, detailed methodology, main innovation, experiments/datasets/baselines/metrics/results if verified, limitations, reusable ideas, writing/figure-design patterns, and uncertainty notes.
- Figure policy: selected papers should include at least one true main figure when available. Every embedded figure must include figure number, original caption, source link/PDF/page, and local provenance. If image extraction fails, include figure number, caption, source, and not-embedded reason. If not inspected, mark `not inspected`. Do not fabricate figure details.
- Keep figure-embedded outputs local under `research_runs/`; do not add paper figure files or figure-embedded outputs to GitHub.
- GitHub/code policy: perform light inspection only when useful. Check whether official GitHub/project page exists, README presence, visible training/evaluation instructions, requirements/environment files, and weak signals such as last update/stars/issues if easy. Do not run code or download large models/datasets. High method value without code can remain selected but mark high method value, low reproducibility.
- Gap policy: provide both paper-centric and gap-centric views; gaps use natural-language titles; list supporting paper full titles, venue/year, and links; separate author-stated limitations from inferred gaps; mark strength as strong, moderate, weak, or exploratory; do not force weak gaps.
- Idea policy: ideas use natural-language titles; include supporting paper full titles and links; explain which observations led to the idea, feasibility, why it is not a minor tweak, a minimum experiment suggestion, and failure risk. Ideas appear after paper-by-paper learning, not before.
- Default staged output: Markdown deep learning digest first. Generate PDF and/or PPTX only after Markdown approval and explicit user request.
- Do not claim publication-grade correctness or invent papers, links, code repositories, figures, captions, methods, experiments, datasets, metrics, or results.

## Required Factuality Rules

- Do not fabricate papers, authors, venues, acceptance status, citations, metrics, links, GitHub repositories, datasets, or experimental results.
- Preserve source provenance for every paper and major claim.
- Mark unverified, conflicting, or inferred information clearly.
- Distinguish main conference, workshop, journal, arXiv preprint, poster, spotlight, oral, submitted paper, survey, dataset/benchmark, and system/tool papers.
- Record official URL when available; otherwise mark official verification as missing.
- Exclude or down-rank papers that cannot be verified for the requested venue scope.
- If the literature is mature or a paper is too complete to extend, say so instead of forcing a weak gap.

## Default Venue Scope

Load `references/cs_top_venues.md` when venue filtering or tiering matters. Defaults include:

- Tier S: CVPR, ICCV, ECCV, NeurIPS, ICML, ICLR, ACL, EMNLP, SIGIR, KDD, WWW/The Web Conference, CHI, SIGMOD, VLDB, ICSE, MICCAI.
- Tier A: AAAI, IJCAI, WACV, NAACL, COLING, CIKM, WSDM, ICDM, UbiComp, UIST, FSE, ASE, OOPSLA, ICDE.

Allow users to override both venues and tiers.

## Scoring Defaults

Paper screening uses 100 points:

- Topic relevance: 25
- Venue quality / paper type: 15
- Method novelty: 15
- Experimental strength: 15
- Reproducibility: 15
- Research idea potential: 10
- Citation / impact signal: 5

Citation count is a weak signal and must not dominate rankings.

Idea scoring uses 100 points across hypothesis clarity, evidence support, novelty, non-triviality, feasibility, dataset availability, baselines, evaluation, compute, implementation cost, user alignment, publication potential, risk, and expected contribution. Load `references/idea_scoring_rubric.md` for details.

## Output Requirements

Default final report sections:

1. Research scope and assumptions
2. Search strategy and sources
3. Candidate paper pool
4. Candidate paper tiering
5. Core paper list
6. Paper cluster analysis
7. Core paper cards
8. Research gap evidence matrix
9. Paper-level idea seeds
10. Merged final research ideas
11. Idea ranking and recommendation
12. Minimum viable experiment plan
13. Risk analysis
14. PPT outline
15. References and source links
16. Uncertainty / verification checklist

## Resource Map

Read only the resources needed for the user's task:

- `references/cs_top_venues.md`: read when venue filtering, tiering, paper type, or custom venue scope matters.
- `references/source_priority.md`: read before any search plan, source triage, API/browser fallback plan, or provenance audit.
- `references/live_source_adapter_policy.md`: read before using optional adapter scripts or interpreting adapter output.
- `references/provenance_schema.md`: read before merging adapter records into candidate paper tables.
- `references/search_strategy.md`: read when building queries, expanding keywords, constraining years/venues, or planning citation/code/dataset expansion.
- `references/citation_and_verification_policy.md`: read before reporting paper acceptance status, code links, metrics, citations, or source confidence.
- `references/uncertainty_policy.md`: read whenever evidence is incomplete, conflicting, indirect, inferred, or only from arXiv/project pages.
- `references/paper_screening_rubric.md`: read before scoring, ranking, excluding, or selecting core papers.
- `references/paper_reading_framework.md`: read before creating paper cards or deciding Layer 1/2/3 reading depth.
- `references/gap_analysis_framework.md`: read before creating gaps, rejecting weak gaps, or building the Gap Evidence Matrix.
- `references/idea_generation_framework.md`: read before generating, merging, deduplicating, or rejecting idea seeds.
- `references/idea_scoring_rubric.md`: read before ranking final ideas or making a top recommendation.
- `references/ppt_structure_template.md`: read before creating a slide outline or PPTX-ready structure.
- `references/github_publication_checklist.md`: read when preparing the skill repository itself for GitHub publication.

Use templates when producing matching artifacts:

- `templates/candidate_paper_table.md`: candidate pool and screening table.
- `templates/paper_card.md`: Layer 2/3 core paper notes.
- `templates/paper_method_card.md`: paper-by-paper methodology learning notes.
- `templates/main_figure_analysis_card.md`: main figure or method diagram analysis.
- `templates/method_taxonomy_table.md`: method-family taxonomy for learning-oriented synthesis.
- `templates/paper_to_gap_matrix.md`: paper-centric mapping from papers to gaps and idea seeds.
- `templates/deep_learning_digest_report.md`: full paper-first learning digest report.
- `templates/candidate_paper_list.md`: verified candidate-paper list with selected/candidate distinction.
- `templates/figure_source_table.md`: figure source, caption, embedding, and uncertainty tracking.
- `templates/ideas_with_paper_links.md`: natural-language idea table with supporting paper links.
- `templates/source_coverage_checklist.md`: venue/year/source coverage and missing-risk checklist.
- `templates/paper_cluster_matrix.md`: cluster-driven synthesis.
- `templates/gap_evidence_matrix.md`: evidence-backed gap analysis.
- `templates/idea_seed_table.md`: paper-level idea seeds.
- `templates/idea_matrix.md`: merged final ideas.
- `templates/idea_ranking_table.md`: ranked recommendation table.
- `templates/slides_outline.md`: Markdown slide outline.
- `templates/speaker_notes_template.md`: speaker notes for slide delivery.
- `templates/final_report_template.md`: complete research scout report.

Use `scripts/` only for local structured inputs that the user has provided or approved. Do not use scripts as a substitute for source verification.

## Script Use

Scripts are optional helpers. They use Python 3 standard library only. Existing v0.2.0 scripts operate on local JSON/CSV/Markdown files. v0.5.0 includes optional no-key adapter scripts for public source lookup. Scripts do not call paid APIs, upload data, delete inputs, or read secrets.

Typical local workflow:

```bash
python scripts/normalize_papers.py raw_papers.csv -o normalized_papers.json
python scripts/score_papers.py normalized_papers.json -o scored_papers.json
python scripts/score_gaps.py gaps.json -o scored_gaps.json
python scripts/deduplicate_ideas.py idea_seeds.json -o merged_ideas.json
python scripts/score_ideas.py merged_ideas.json -o ranked_ideas.json
python scripts/validate_records.py scored_papers.json
python scripts/export_markdown_report.py --papers scored_papers.json --gaps scored_gaps.json --ideas ranked_ideas.json -o final_report.md
python scripts/build_ppt_outline.py --papers scored_papers.json --gaps scored_gaps.json --ideas ranked_ideas.json -o slides_outline.md
```

Optional adapter-assisted workflow:

```bash
python scripts/search_sources.py --source dblp --query "RAG evaluation" -o source_results.json
python scripts/verify_papers.py candidate_papers.json --sources dblp,acl,openreview,cvf -o verified_papers.json
python scripts/enrich_papers.py candidate_papers.json --sources dblp,arxiv -o enriched_papers.json
```

Adapter rules:

- arXiv is preprint-only and must never verify accepted conference status.
- OpenReview acceptance requires explicit accepted/poster/oral/spotlight status.
- ACL Findings/demo papers remain Findings/demo, not main-conference papers.
- CVF verification applies only to clear CVPR/ICCV/ECCV main proceedings pages.
- DBLP is metadata verification, not code or full paper-content verification.
