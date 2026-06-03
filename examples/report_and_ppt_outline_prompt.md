# Example Prompt: Report And PPT Outline From Existing Records

## Purpose

Use this when you already have a candidate paper table, gap table, or idea table and want a clean report plus Markdown PPT outline.

## When To Use

- You do not need a new live search.
- You want to preserve existing provenance fields.
- You want supervisor-meeting materials without generating PPTX.

## Prompt Text

```text
Use cs-top-conference-research-scout to turn my existing records into a research report and Markdown PPT outline.

Inputs:
- candidate/scored paper records: [path]
- gap evidence records: [path]
- idea records: [path]

Do not run a new literature search.
Do not generate PPTX.
Validate schema/provenance first.
Preserve acceptance_verification_status, paper_type, verified_fields, uncertain_fields, source_records, and notes.

Report requirements:
- candidate paper summary with cautious source labels
- cluster matrix
- Gap Evidence Matrix
- idea ranking and recommendation
- minimum viable experiment plan
- verification checklist

PPT outline requirements:
- 15-slide supervisor-meeting outline
- cluster/gap/idea-driven main deck
- evidence-hygiene summary slide
- paper-by-paper details only as backup slide suggestions
```

## Expected Output

A Markdown report and Markdown slide outline generated from existing records.

## Safety / Verification Cautions

Report and outline generation summarize the evidence you provide. They do not prove the records are correct.

