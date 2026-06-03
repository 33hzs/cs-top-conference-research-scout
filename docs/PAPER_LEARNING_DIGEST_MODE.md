# Paper-Centric Learning Digest Mode

## Purpose

Paper-Centric Learning Digest Mode helps users learn a research direction paper by paper. It is designed for methodology understanding, figure-reading practice, taxonomy building, gap mapping, and idea inspiration.

Use this mode when the user wants to understand how a field works, not only to find publishable research gaps.

## When To Use

Use this mode when the user asks to:

- learn a research direction;
- summarize core papers one by one;
- understand methodology and model design;
- analyze the main figure or method diagram of each paper;
- compare methods across papers;
- map papers to gaps;
- prepare learning notes, reading group slides, or a teaching-oriented PPT outline.

## Difference From Research Scout Mode

| Mode | Main goal | Default organization | Typical deliverable |
|---|---|---|---|
| Research Scout Mode | Find gaps and feasible ideas | cluster/gap/idea-driven | research report + supervisor pitch outline |
| One-Step Research-to-PPT Mode | End-to-end scout from topic to report/PPT outline | topic-to-deliverable workflow | candidate papers, gaps, ideas, report, PPT outline |
| Paper-Centric Learning Digest Mode | Learn papers deeply and build methodology intuition | paper-by-paper plus taxonomy/gap matrices | learning digest, method cards, figure analysis, reading PPT outline |

## Required Inputs

Minimum:

- research topic, paper list, or direction

Recommended:

- target venues and years;
- whether to include arXiv-only papers;
- number of core papers to study;
- whether official PDFs are available;
- whether the user wants Markdown notes, PPT outline, or both;
- learning goal, such as methodology, figure design, experiments, or idea inspiration.

## Expected Outputs

- scope and source assumptions;
- core paper list with links and verification status;
- paper-by-paper method cards;
- main figure analysis cards;
- method taxonomy table;
- paper-to-gap matrix;
- Gap Evidence Matrix;
- ranked ideas with supporting paper names and links;
- learning-oriented Markdown digest;
- learning-oriented PPT outline;
- optional PDF/Markdown reading notes when requested.

## Paper-By-Paper Method Card Schema

Use `templates/paper_method_card.md`.

Required fields:

- paper ID;
- title;
- source link / official link / PDF link;
- venue and year;
- verification status;
- problem;
- method in 1-2 sentences;
- methodology details;
- model/algorithm components;
- training or optimization strategy;
- experiments and datasets;
- key results, if verified;
- limitations;
- reusable ideas;
- related gaps;
- uncertainty notes.

## Main Figure Analysis Schema

Use `templates/main_figure_analysis_card.md`.

Main figure analysis must be based on an official PDF, official paper page, or user-provided figure. If the full paper or official figure has not been inspected, mark the field as `not inspected`.

Required fields:

- paper ID and title;
- figure source;
- figure number/name;
- what the figure shows;
- visual structure;
- method pipeline represented;
- inputs, outputs, modules, losses, data flow, or evaluation flow;
- what makes the figure effective;
- what is missing or ambiguous;
- how a student could redraw it;
- uncertainty notes.

## Method Taxonomy Table

Use `templates/method_taxonomy_table.md`.

Organize papers by:

- task;
- method family;
- model architecture;
- supervision/data regime;
- key modules;
- training objective;
- evaluation setting;
- strengths;
- limitations;
- reusable design pattern.

## Paper-To-Gap Matrix

Use `templates/paper_to_gap_matrix.md`.

For each paper, map:

- explicit limitations;
- implicit gaps;
- dataset/evaluation gaps;
- robustness/generalization gaps;
- efficiency/deployment gaps;
- reproducibility gaps;
- possible follow-up ideas.

## Gap Evidence Matrix

Learning Digest Mode still uses a Gap Evidence Matrix, but it should preserve both:

- paper-centric evidence: what each paper says or implies;
- gap-centric evidence: which papers support each gap.

Do not invent gaps. If a paper is too complete or hard to extend, say so.

## Ranked Ideas With Paper Names And Links

Each idea should include:

- idea title;
- supporting paper names;
- source links;
- related gap IDs;
- why the idea follows from the papers;
- feasible first experiment;
- why the idea may fail.

Do not generate ideas without paper evidence. It is acceptable to produce fewer ideas when the papers mostly support learning rather than extension.

## PPT / PDF Output Guidance

Learning-oriented PPTs should teach the field, not only pitch a project.

Suggested structure:

1. topic and learning goal;
2. literature map;
3. method taxonomy;
4. paper-by-paper method cards;
5. representative main figure analysis;
6. paper-to-gap matrix;
7. gap evidence matrix;
8. idea inspiration table;
9. ranked ideas;
10. reading checklist and next steps.

PDF or Markdown reading notes can be used for deeper paper-by-paper learning. PPTX should remain optional and should only be generated when a PPTX-capable tool is available and the user explicitly requests it.

## Cautions

- Main figure analysis requires official PDF, official paper page, or user-provided figure inspection.
- Methodology analysis is weaker if only title/abstract metadata was inspected.
- Mark uninspected figures and unverified method details clearly.
- Do not claim publication-grade correctness.
- Do not treat arXiv-only papers as accepted conference papers.

