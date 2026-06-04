# CS 顶会科研选题助手

[English](README.md) | [简体中文](README.zh-CN.md)

![License](https://img.shields.io/badge/license-Apache--2.0-blue)
![Version](https://img.shields.io/badge/version-v0.5.0-brightgreen)
![Python](https://img.shields.io/badge/python-3.x-blue)
![Agent Skill](https://img.shields.io/badge/agent%20skill-Codex%20%7C%20Claude%20Code%20%7C%20Cursor-purple)
![Status](https://img.shields.io/badge/status-controlled%20workflow-orange)

从研究方向到顶会论文池、Research Gap、Idea 排名与组会 PPT 大纲的一站式 Agent Skill。

`cs-top-conference-research-scout` 面向计算机科学科研选题场景，帮助 Codex、Claude Code、Cursor 等 AI 编程/科研 Agent 完成顶会论文检索规划、来源核验、候选论文筛选、研究空白分析、选题想法生成与排序、Markdown 报告和组会 PPT 大纲。

## 项目简介

这个项目不是简单的论文摘要器，而是一个“证据优先”的科研工作流。它会要求 Agent 保留来源、区分论文类型、标注不确定性，并把论文阅读结果组织成可以和导师讨论的研究问题、实验想法和展示大纲。

## 适合谁使用

- 准备组会汇报或开题报告的研究生。
- 想快速进入新方向的科研人员。
- 需要比较多个选题方向的课题组。
- 需要稳定科研工作流的 AI coding / research agents。

## 一句话快速使用

```text
Use cs-top-conference-research-scout to scout [TOPIC] from [VENUES] during [YEARS]. Find candidate papers, select at least 10 core papers if enough verified papers exist, build a Gap Evidence Matrix, rank research ideas, and generate a supervisor-meeting PPT outline. Generate PPTX only if supported. Preserve provenance and uncertainty.
```

如果只知道研究方向，也可以只提供 topic。Skill 会默认使用最近 5 年、默认 CS 顶会范围、30-50 篇候选论文目标、能核验时至少 10 篇核心论文、Markdown 报告和组会 PPT 大纲。

## Paper-Centric Learning Digest Mode

Research Scout Mode 更偏向找 gap 和 idea；Paper-Centric Learning Digest Mode 更偏向“学懂一个方向”。

适合想训练 methodology sense 和 figure-design sense 的用户：

- 逐篇论文方法卡片；
- 每篇论文 methodology 总结；
- main figure / method diagram 分析；
- method taxonomy table；
- paper-to-gap matrix；
- Gap Evidence Matrix；
- 带论文名称和链接的 idea inspiration；
- 学习型 Markdown 笔记或 PPT 大纲。

主图分析必须基于官方 PDF、官方论文页或用户提供的图。如果没有实际阅读 PDF 或主图，应明确标注 `not inspected`。

### Learning Digest Mode v2: Paper-Centric Deep Learning

Learning Digest Mode v2 不是只找 gap 和 idea，而是 paper-first 的深度学习工作流：逐篇理解 methodology、真实 main figure、figure-design sense、method taxonomy、paper-to-gap mapping 和 idea inspiration。

- selected papers 和 candidate papers 必须分开：selected papers 做更深的 methodology 与 main figure 分析；candidate papers 保留 verified metadata、method family、selection priority 和 uncertainty notes。
- selected papers 的 main figure 应尽量包含 figure number、original caption、official PDF/page source、可本地嵌入的 figure，以及 `not inspected` 或 not-embedded reason。
- gaps 和 ideas 使用自然语言标题，不使用 G01/I01 作为主要可见标签；supporting papers 必须包含完整论文标题、venue/year 和链接。
- coverage 只能表述为 comprehensive within checked official/trusted sources，不能声称绝对完整。
- figure-embedded outputs 和 paper figures 应保留在本地 `research_runs/`，不要提交到 GitHub。

详见 [Paper-Centric Deep Learning Digest Mode](docs/PAPER_LEARNING_DIGEST_MODE.md) 和 [prompt examples](examples/paper_learning_digest_prompt.md)。

### Markdown-only learning digest default

Paper-Centric Deep Learning Digest Mode 现在默认产出一个完整的 Markdown-only 学习 digest。PPTX/PDF 只是可选导出，只有用户明确要求后才生成。

默认学习 digest 要求：

- selected papers 默认 10-15 篇，只有充分理由时最多扩展到 20 篇；
- candidate papers 目标 30-50 篇；
- deep-learning-style topic 的默认 venue scope 为 CVPR, ICCV, ECCV, NeurIPS/NIPS, ICLR, ICML, AAAI；
- candidate rows 必须标注 selected core / candidate / background anchor / excluded boundary / unresolved source row；
- selected paper sections 必须包含 方法专家解读、学生友好解释、methodology bullets、figure design analysis、创新点、局限、idea 启发和 实验与证据简表；
- 只有 source/caption/image mapping 可靠时才嵌入真实论文图，且只放在本地 `research_runs/` 输出中；
- paper figures 不提交到 GitHub；
- code/project labels 必须是 human-readable labels，不使用 raw machine labels；
- 声称 final-ready 之前必须运行 `templates/markdown_learning_digest_quality_checklist.md` 并修复失败项。

## Codex / Claude Code 使用方式

Codex 示例：

```text
Use the skill in this repository. Read SKILL.md and use one-step research-to-PPT mode for [TOPIC]. Scope: [VENUES], [YEARS]. Preserve provenance and uncertainty. Generate a Markdown report and supervisor-meeting PPT outline; generate PPTX only if supported and approved.
```

Claude Code 示例：

```text
Use cs-top-conference-research-scout from this repository. Start from SKILL.md, read only the relevant references/templates, and scout [TOPIC] from [VENUES] during [YEARS]. Select at least 10 core papers if enough verified papers exist, otherwise explain the shortage.
```

## 输入什么

最低输入：

- 研究方向或题目

推荐输入：

- 研究方向
- 关键词
- 目标会议或领域范围
- 时间范围
- 是否允许 arXiv-only 论文作为补充
- 是否需要 PPTX
- 算力、数据、时间等实验约束

## 输出什么

- research plan 和默认假设
- candidate paper pool
- core papers 或数量不足说明
- paper clusters
- Gap Evidence Matrix
- paper-level idea seeds
- ranked research ideas
- minimum viable experiment plan
- final Markdown report
- supervisor-meeting PPT outline
- verification checklist

## 工作流图

```mermaid
flowchart TB
    subgraph Input["输入层"]
        A["研究方向"]
        B["关键词"]
        C["会议范围"]
        D["年份"]
    end

    subgraph Evidence["证据层"]
        E["来源检索"]
        F["会议与论文类型核验"]
        G["来源 Provenance + 不确定性"]
    end

    subgraph Synthesis["综合层"]
        H["候选论文池"]
        I["核心论文选择"]
        J["论文聚类"]
        K["Gap Evidence Matrix"]
        L["Idea 排名"]
    end

    subgraph Deliverables["交付层"]
        M["Markdown 报告"]
        N["组会 PPT 大纲"]
        O["可选 PPTX"]
    end

    A --> E
    B --> E
    C --> F
    D --> F
    E --> H
    F --> H
    G --> K
    G --> L
    H --> I
    I --> J
    J --> K
    K --> L
    L --> M
    M --> N
    N --> O
    G -. "trust guard" .-> M
    G -. "trust guard" .-> N
```

## 功能矩阵

| 功能 | 状态 | 说明 |
|---|---:|---|
| 一步式 research-to-PPT | 支持 | 给出 topic 和可选范围即可启动。 |
| 顶会导向检索 | 支持 | 默认包含主流 CS Tier S/A 会议范围。 |
| Adapter MVP | 支持 | DBLP、ACL Anthology、OpenReview、CVF、arXiv。 |
| Markdown 报告 | 支持 | 保留来源和不确定性。 |
| PPT 大纲 | 支持 | 面向组会和导师讨论。 |
| PPTX 生成 | 可选/非默认 | 仅在工具可用且用户明确要求时生成。 |
| full-PDF 自动阅读 | 暂缓 | 仍需人工阅读关键论文。 |
| 代码复现检查 | 暂缓 | code link 不等于已复现。 |
| Semantic Scholar / OpenAlex | 暂缓 | 未来可做 enrichment，不做录用状态核验。 |

## 可信边界 / 证据卫生

- arXiv-only 论文保持 `preprint_only`，不能当作已录用顶会论文。
- DBLP 主要用于 bibliographic metadata，缺少官方上下文时只算 metadata/partial verification。
- OpenReview 只有在 accepted/poster/oral/spotlight 状态明确时才用于录用状态判断。
- CVF 只在页面明确属于 CVPR/ICCV/ECCV main proceedings 时用于主会核验。
- ACL Findings、demo、workshop、non-main 记录必须和主会论文分开。
- GitHub/code link 未检查前只能标注为 unverified。
- 不确定性、来源、verified fields、uncertain fields 必须保留。
- citation count 只是弱信号，不能主导排序。

## 安装与验证

```bash
git clone https://github.com/33hzs/cs-top-conference-research-scout.git
cd cs-top-conference-research-scout
python quick_validate.py
python tests/run_adapter_fixture_tests.py
python tests/run_record_validation_tests.py
```

这些默认检查是本地可复现的，不需要付费 API key。

## 示例 Prompt

RAG reliability：

```text
Use cs-top-conference-research-scout in one-step research-to-PPT mode for RAG evaluation and retrieval-augmented generation reliability. Scope: SIGIR, ACL, EMNLP, NAACL, WWW, KDD, ICLR, NeurIPS, 2021-2026. Include arXiv only as supplementary evidence. Produce candidate papers, core papers, clusters, gaps, ranked ideas, a Markdown report, and a supervisor-meeting PPT outline.
```

医学图像分类：

```text
Use cs-top-conference-research-scout in one-step research-to-PPT mode for lightweight Vision Transformers in medical image classification under limited data or cross-dataset generalization. Scope: MICCAI, CVPR, ICCV, ECCV, NeurIPS, ICLR, ICML, 2021-2026. Preserve provenance and uncertainty.
```

## 常见问题

### 可以直接生成 PPTX 吗？

默认不生成。Skill 会先生成 Markdown PPT outline。只有用户明确要求，并且当前环境有 PPTX 工具时，才进入 PPTX 生成。

### 能保证找全所有论文吗？

不能。它是 controlled research-scouting workflow，不是 live search engine。正式学术使用前仍需人工核验和补充检索。

### arXiv 论文能用吗？

可以作为补充证据使用。但 arXiv-only 论文不能被标记为已录用顶会论文，除非有独立官方来源证明。

### 如果找不到 10 篇核心论文怎么办？

应该明确说明不足原因，并使用已核验的 direct papers 加 adjacent/foundational papers。不能为了凑数编造论文。

### 会检查 GitHub 代码是否真的可复现吗？

不会。当前版本不会做代码复现检查。代码链接只有在明确核验后才能提高可信度。

### 需要 API key 吗？

默认不需要。Adapter MVP 使用公开 no-key 来源。

## 可信边界说明

本项目强调可信科研工作流，而不是夸大自动化能力：

- 不是 live search engine。
- 不是 publication-ready literature review generator。
- 不保证 publication-grade correctness。
- 不自动完整阅读 PDF。
- 不自动检查代码复现。
- 不默认生成 PPTX。
- 不包含 Semantic Scholar/OpenAlex adapters。
- 不以 citation count 作为第一排序信号。

## 许可证

Apache-2.0。项目内容为重新编写，仅在工作流设计层面参考了现有 scientific agent skills 和 academic presentation skill 的高层思路，没有复制大段文本、代码或模板。
