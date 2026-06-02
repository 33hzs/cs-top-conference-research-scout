# Script Regression Tests

These tests use synthetic placeholder records only. They do not run a real literature search.

## Empty Supporting Papers

Input gap:

```json
[
  {
    "gap_id": "G-SYN-EMPTY",
    "gap_title": "Synthetic unsupported gap",
    "supporting_papers": "",
    "confidence_score": 80,
    "feasibility_score": 80,
    "importance_score": 80,
    "risk_level": "low"
  }
]
```

Expected:

- `support_count` is `0`.
- `evidence_backed` is `false`.
- `gap_warning` states that there are no supporting papers.
- The gap is not ranked above evidence-backed gaps merely because confidence/feasibility are high.

## Workshop Venue Scoring

Input paper:

```json
[
  {
    "paper_id": "P-SYN-WORKSHOP",
    "title": "Synthetic workshop paper",
    "venue": "CVPR",
    "venue_tier": "S",
    "paper_type": "workshop paper",
    "official_url": "https://example.org/workshop",
    "relevance_score": 90
  }
]
```

Expected:

- Venue score is workshop-level, not main-conference-level.
- The paper is not automatically categorized as `Core` solely because `venue` contains `CVPR`.

## PPT Outline Multi-Input CLI

Command:

```bash
python scripts/build_ppt_outline.py --papers scored_papers.json --gaps scored_gaps.json --ideas ranked_ideas.json -o slides_outline.md
```

Expected:

- Command succeeds.
- Slides 6-9 include concrete summaries from papers and gaps when available.
- The outline remains cluster-driven, gap-driven, and idea-driven.
