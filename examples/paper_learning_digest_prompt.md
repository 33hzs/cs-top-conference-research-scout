# Example Prompts: Markdown-Only Paper-Centric Deep Learning Digest

Use these prompts when the goal is to learn a research direction paper by paper. These are prompt examples, not controlled demo outputs.

## Generic Deep Learning Digest Prompt

```text
Use cs-top-conference-research-scout in Paper-Centric Deep Learning Digest Mode.

Topic: [research direction]
Venue scope: [venues, or use defaults]
Time window: [years, or use recent 3-5 years]
Language: [Chinese / English]
Learning goal: learn important papers, methodology, figure-design sense, candidate paper landscape, research gaps, and idea inspirations.

Default behavior:
- Produce one complete Markdown-only learning digest.
- Do not generate PPTX/PDF unless I explicitly request it later.
- Build a candidate pool of 30-50 papers when feasible.
- Select 10-15 papers for deeper learning; expand to max 20 only if strongly justified.
- Keep selected papers separate from candidate papers.
- Exclude dataset distillation, dataset condensation, synthetic dataset generation, and coreset construction unless I explicitly request them.
- Search comprehensively within checked official/trusted sources, but do not claim absolute completeness.

For every selected paper, include:
- full title, authors, venue/year, paper type, official page, PDF link, code/project link or human-readable code status, and source confidence
- 一句话速览
- 方法专家解读
- 学生友好解释
- 5-8 methodology bullets
- 实验与证据简表 with conservative extracted/not-extracted fields
- 主图与 Figure Design Analysis
- 创新点总结
- 局限与注意点
- 对后续 idea 的启发

Figure policy:
- Use real paper figures only when source/caption/image mapping is reliable.
- If a reliable figure is unavailable, keep a clean figure-pending note.
- Do not use placeholders, mismatched images, or AI-generated replacement paper figures.
- Do not commit paper figures to GitHub.

Candidate table:
- Use roles: selected core / candidate / background anchor / excluded boundary / unresolved source row.
- Include real title, venue/year, official link, PDF link or "PDF: not captured in this run", code/project link or human-readable code status, method family, concise method summary, and verification note.
- Do not leave a bare "PDF" token.
- Do not use machine-style code labels.

Synthesis:
- Include selected overview, selected deep readings, candidate list, candidate method taxonomy, Paper-to-Gap Matrix, Research Gap Summary, Ranked Ideas with Supporting Papers, Source Coverage and Uncertainty Checklist, and final learning advice.
- Use natural-language gap and idea titles, not G01/I01 labels.
- Supporting papers must use full titles and links.

Before final response:
- Run the Markdown learning digest quality checklist.
- Repair failing sections only.
- State whether the digest is final-ready for personal learning, usable with caveats, or needs manual source/PDF review.
```

## Model KD Deep Learning Example

```text
Use cs-top-conference-research-scout in Paper-Centric Deep Learning Digest Mode.

Topic: model knowledge distillation for efficient, accurate, robust, and transferable neural models
Keywords: knowledge distillation, teacher-student learning, logits, feature maps, attention transfer, relational distillation, self-distillation, online distillation, transformer distillation, calibration, robustness, negative transfer
Venue scope: CVPR, ICCV, ECCV, NeurIPS, ICLR, ICML, AAAI
Time window: 2021-2026
Language: Chinese dominant, preserve necessary English technical terms and paper titles.
Learning goal: understand Model KD methodology paper by paper, learn figure design, build a method taxonomy, map papers to limitations/gaps, and generate feasible idea inspiration.

Important boundary:
- This is model knowledge distillation, not dataset distillation.
- Keep dataset distillation, dataset condensation, synthetic dataset generation, and coreset construction excluded unless only mentioned as excluded boundary records.

Output:
- Markdown only.
- selected paper overview with 10-15 selected papers
- selected paper deep reading sections using the required structure
- candidate paper table with 30-50 records when feasible
- candidate method taxonomy
- Paper-to-Gap Matrix
- Research Gap Summary
- Ranked Ideas with Supporting Papers
- Source Coverage and Uncertainty Checklist
- final learning advice
- Markdown quality checklist result and targeted repair if needed

Do not fabricate papers, links, code repositories, figures, captions, datasets, metrics, formulas, limitations, or results.
```

## Medical Image Classification Example

```text
Use cs-top-conference-research-scout in Paper-Centric Deep Learning Digest Mode.

Topic: deep learning methods for medical image classification under limited labels and cross-dataset generalization
Venue scope: MICCAI, CVPR, ICCV, ECCV, NeurIPS, ICLR, ICML, AAAI
Time window: 2021-2026
Learning goal: learn methodology and figure-design patterns for medical image classification papers, especially model architecture, data regime, evaluation protocol, robustness/generalization, and feasible thesis ideas.

Selection guidance:
- Build 30-50 candidates when feasible.
- Select 10-15 papers for deeper reading.
- Include foundation/benchmark papers only when needed for context.
- Separate main-conference papers, workshop papers, journals, and arXiv-only preprints.

For selected papers, inspect official PDFs or official pages for main figures when available. Include figure number, original caption, source, and whether image-level inspection was completed. If reliable mapping is unavailable, mark figure pending.

Output Markdown only. Do not generate PPTX/PDF unless explicitly requested later.
```

## RAG Example

```text
Use cs-top-conference-research-scout in Paper-Centric Deep Learning Digest Mode.

Topic: RAG evaluation and retrieval-augmented generation reliability
Venue scope: SIGIR, ACL, EMNLP, NAACL, WWW, KDD, ICLR, NeurIPS, ICML
Time window: 2021-2026
Learning goal: understand benchmark design, retrieval/generation methodology, reliability failure modes, evaluation metrics, main figures, paper-to-gap mapping, and idea inspiration.

Separate:
- direct RAG reliability papers
- benchmark/evaluation anchors
- retrieval-only background
- LLM hallucination background
- Findings/demo/workshop records
- arXiv-only preprints

For selected papers, include full title, authors, venue/year, official link, PDF link, code/project status, figure design analysis, experiments/evidence table, and uncertainty notes. Use natural-language gap and idea names with supporting paper full titles and links.

Output Markdown only unless I explicitly request a PPT outline or PPTX/PDF later.
```

## Chinese-Output Example With English Technical Terms

```text
Use cs-top-conference-research-scout in Paper-Centric Deep Learning Digest Mode.

请用中文作为主要解释语言，但保留论文标题的英文原名，并保留关键技术术语的英文写法，例如 knowledge distillation, logits, feature maps, calibration, KL divergence, ECE, NLL, teacher-student mismatch。

Topic: model knowledge distillation for efficient vision models
Venue scope: CVPR, ICCV, ECCV, NeurIPS, ICLR, ICML, AAAI
Time window: 2021-2026
Learning goal: 逐篇学习 selected papers 的 methodology、main figure design、实验设置、局限性、paper-to-gap mapping 和 idea inspiration。

要求：
- 输出一个完整 Markdown-only learning digest。
- 不生成 PPTX/PDF。
- selected papers 默认 10-15 篇；candidate pool 尽量 30-50 篇。
- candidate table 必须区分 selected core / candidate / background anchor / excluded boundary。
- selected papers 必须包含 方法专家解读、学生友好解释、5-8 methodology bullets、主图与 Figure Design Analysis、创新点、局限、idea 启发、实验与证据简表。
- candidate papers 不需要默认提取 figure，但需要 verified source metadata 和方法分类。
- gaps 和 ideas 使用自然语言标题，并列出 supporting papers 的完整标题、venue/year 和链接。
- 运行 Markdown learning digest quality checklist，失败则 targeted repair 后再声明 final-ready。
```
