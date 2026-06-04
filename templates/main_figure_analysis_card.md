# Main Figure Analysis Card

Use this only for figures inspected from an official PDF, official paper page, or user-provided figure. If the figure was not visually inspected or source/caption/image mapping is not reliable, mark it as figure pending and do not fabricate visual details.

## Paper Identity

- Full paper title:
- Authors:
- Venue/year:
- Official URL:
- PDF / figure source:

## Reliable Figure Source

- Figure number or name:
- Original caption:
- Source page / PDF link:
- Embedded image path, if local and allowed under `research_runs/`:
- Mapping verification note:

Use a compact `<details>` block for full source/caption/local-path details in the final digest.

## If Figure Is Pending

Use this clean sentence:

```text
主图待提取：本轮未能可靠嵌入该论文主图，因此此处不做图像级分析。
```

Do not use placeholder boxes, mismatched extracted images, or AI-generated replacements.

## What The Figure Communicates

Describe the figure in plain language based on the inspected source.

## Visual Structure

- Main panels:
- Flow direction:
- Inputs:
- Teacher/student paths, if applicable:
- Modules:
- Loss/objective arrows:
- Outputs/evaluation:
- Supervision placement:

## Design Rationale

Explain why the authors likely designed the figure this way and what the order, arrows, panels, or contrasts help the reader understand.

## Student Learning Takeaways

- What visual choices are worth learning:
- How to borrow the design logic for a future method figure:
- What is confusing or incomplete:
- Which equation/table/text section must be read together with the figure:

## Uncertainty Notes

State whether analysis is image-level inspected, caption/source-only, or pending. Keep uncertainty concise.
