# Example Prompts: Paper-Centric Deep Learning Digest

Use these prompts when the goal is to learn a research direction paper by paper. These are prompt examples, not controlled demo outputs.

## Generic Deep Learning Digest Prompt

```text
Use cs-top-conference-research-scout in Paper-Centric Deep Learning Digest Mode.

Topic: [research direction]
Venue scope: [venues]
Time window: [years]
Learning goal: learn the field paper by paper, understand methodology, inspect true main figures when available, build method taxonomy, map papers to gaps, and get idea inspiration.

Coverage:
- Build a candidate pool of 30-50 papers when feasible.
- Select 10-15 papers for deeper learning; expand to 20 only if enough verified high-quality papers exist.
- If fewer than 10 selected papers are available, explain why and do not fabricate.
- Search comprehensively within checked official/trusted sources, but do not claim absolute completeness.
- Produce a source coverage checklist with venue/year/source searched and missing-source risks.

For each selected paper, include:
- full title, authors, venue/year, paper type, official link, PDF link, code/project link if available, and verification status
- problem addressed
- method in 1-2 sentences
- detailed methodology explanation
- true main figure if available, figure number, original caption, source link, and image-level inspection status
- explanation of what the figure shows and how the authors designed it
- how a student could redraw or learn from the figure
- experiments, datasets, baselines, metrics, and main results if verified
- limitations, reusable ideas, writing/figure-design patterns, and uncertainty notes

For each candidate paper, include:
- full title, authors, venue/year, paper type, official link, PDF link if available, code/project link if available
- method family, method in one sentence, why candidate rather than selected, selection priority, verification status, source uncertainty, and lightweight code status if available

Use natural-language paper/gap/idea labels. Do not use P01/G01/I01 as the main visible labels. Do not fabricate papers, figures, captions, methods, links, datasets, metrics, code repositories, or results.

Output Markdown first. Generate PDF or PPTX only after Markdown approval.
```

## Model KD Deep Learning Example

```text
Use cs-top-conference-research-scout in Paper-Centric Deep Learning Digest Mode.

Topic: model knowledge distillation for efficient, accurate, robust, and transferable neural models
Keywords: knowledge distillation, teacher-student learning, logits, feature maps, attention transfer, relational distillation, self-distillation, online distillation, transformer distillation, calibration, robustness, negative transfer
Venue scope: CVPR, ICCV, ECCV, NeurIPS, ICLR, ICML, AAAI
Time window: 2021-2026
Learning goal: understand model KD methodology paper by paper, learn true main figure design, build a method taxonomy, map papers to limitations/gaps, and generate feasible idea inspiration.

Important boundary:
- This is model knowledge distillation, not dataset distillation.
- Exclude dataset distillation, dataset condensation, synthetic dataset generation, and coreset construction unless only mentioned as excluded background.

Output:
- selected paper list with full paper titles, venue/year, official links, PDF links, and verification status
- paper-first deep method cards for 10-15 selected papers
- candidate paper list for the broader candidate pool
- figure source table with figure number, original caption, source, embedded/not embedded status, and uncertainty
- method taxonomy table
- paper-to-gap matrix
- natural-language gap summary table
- ranked idea inspiration table with supporting full paper titles and links
- short minimum experiment suggestions
- source coverage checklist

Use full paper titles as primary identifiers, not P01/P02. Do not overclaim publication-grade correctness.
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

For selected papers, inspect official PDFs or official pages for main figures when available. Include figure number, original caption, source, and whether image-level inspection was completed. If not inspected, mark not inspected.

Output Markdown first. Do not generate PPTX/PDF unless explicitly requested later.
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

For selected papers, include full title, authors, venue/year, official link, PDF link, code/project link if available, main figure source/caption, and uncertainty notes. Use natural-language gap and idea names with supporting paper full titles and links.
```

## Chinese-Output Example With English Technical Terms

```text
Use cs-top-conference-research-scout in Paper-Centric Deep Learning Digest Mode.

请用中文输出主要解释，但保留论文标题的英文原名，并保留关键技术术语的英文写法，例如 knowledge distillation, logits, feature maps, calibration, KL divergence, ECE, NLL, teacher-student mismatch。第一次出现重要术语时，可以用中文解释加英文括号。

Topic: model knowledge distillation for efficient vision models
Venue scope: CVPR, ICCV, ECCV, NeurIPS, ICLR, ICML
Time window: 2021-2026
Learning goal: 逐篇学习 selected papers 的 methodology、main figure 设计、实验设置、局限性、paper-to-gap mapping 和 idea inspiration。

要求：
- 使用完整论文标题作为主要标识，不要用 P01/P02/G01/I01 作为主要可见标签。
- selected papers 默认 10-15 篇；candidate pool 尽量 30-50 篇。
- selected papers 要包含 figure number、original caption、figure source、是否 image-level inspected。
- candidate papers 不需要默认提取 figure，但需要 verified source metadata 和方法分类。
- gaps 和 ideas 使用自然语言标题，并列出 supporting papers 的完整标题、venue/year 和链接。
- 输出 Markdown first；不要生成 PPTX/PDF，除非我之后明确批准。
```
