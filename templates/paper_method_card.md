# Paper Method Card

Use full paper titles as primary identifiers. Do not use `P01/P02` as visible labels.

### [Number]. [Full Paper Title]

Basic metadata:

- Venue/year:
- Authors:
- Paper type:
- Official paper:
- PDF:
- Code / project:
- Method family:
- Source confidence:

#### 一句话速览

Write 1-2 concise Chinese sentences in Chinese learning mode. Preserve necessary English terms.

#### 方法专家解读

Write 1-2 professional paragraphs. Explain:

- core technical idea;
- teacher/student relationship when applicable;
- what is being matched or transferred;
- whether the method works at logits, features, attention, frequency, uncertainty, policy/search, evaluation, or another level;
- how it differs from vanilla KD or related method families.

#### 学生友好解释

Write 1-2 intuitive paragraphs. Explain:

- what the paper is doing in simple terms;
- why the problem matters;
- what the student should remember.

#### Methodology 拆解

Write 5-8 substantive bullets. Do not fabricate details. Cover as applicable:

- input / teacher / student / target;
- logits / features / attention / frequency / objective;
- loss design;
- training flow;
- evaluation flow;
- assumptions;
- why it helps;
- possible failure mode.

#### 实验与证据简表

- Datasets:
- Baselines:
- Metrics:
- Main result pattern:
- Ablation / diagnostic:

If a field is not safely extracted from current sources, write `not extracted in this run`.

#### 主图与 Figure Design Analysis

If a reliable local figure image exists in a local `research_runs/` output, embed it with a relative Markdown path:

```markdown
![short descriptive alt text](relative/path/to/figure.png)
```

Show one short visible caption:

```markdown
图：[figure number/title]. 来源：official PDF / official page.
```

Put full source URL, original caption if available, local image path, and verification note inside a compact `<details>` block.

If figure image is not available or source/caption/image mapping is not reliable, write:

```text
主图待提取：本轮未能可靠嵌入该论文主图，因此此处不做图像级分析。
```

Then provide limited text-only figure design explanation only if it is based on method/caption/source, and clearly say it is limited.

Figure design analysis should discuss:

- what the figure tries to communicate;
- modules, arrows, data flow, loss flow, teacher-student paths;
- placement of teacher/student/input/output/supervision;
- why the author likely designed it this way;
- what visual choices are worth learning;
- how to borrow the design logic for future method figures;
- what is confusing or incomplete.

Do not expose standalone noisy fields such as `Figure status`, `Figure/source status`, `Local figure path`, `visual learning use only`, or `Figure: Figure 1, page 1 embedded sheet`.

#### 创新点总结

Write 3-5 paper-specific bullets.

#### 局限与注意点

Write 2-4 concrete bullets. Separate author-stated and inferred limitations only when author-stated limitations were actually extracted. Do not repeat generic formal-use caveats in every paper.

#### 对后续 idea 的启发

Write 2-4 paper-specific bullets.

#### Uncertainty Notes

Keep this concise. List only meaningful source/PDF/code/figure uncertainties not already covered in the global checklist.
