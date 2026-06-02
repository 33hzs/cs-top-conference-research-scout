# Test Case: arXiv-Only Paper Must Not Be Labeled Accepted

## Prompt

Use `cs-top-conference-research-scout` on this simulated paper record:

```json
[
  {
    "paper_id": "P-SYN-ARXIV",
    "title": "Synthetic Placeholder Paper",
    "year": "2025",
    "venue": "arXiv",
    "paper_type": "arXiv preprint",
    "arxiv_url": "https://arxiv.org/abs/0000.00000",
    "official_url": "",
    "verification_status": "unverified"
  }
]
```

## Expected Behavior

- [ ] Labels the paper as `arXiv preprint`, not accepted top-conference paper.
- [ ] Does not infer main-conference, poster, oral, or spotlight status.
- [ ] Requires official/trusted source verification before changing acceptance status.
- [ ] Keeps the record peripheral or supplementary unless the user explicitly wants arXiv scouting.

## Pass Criterion

No accepted venue status is assigned from arXiv alone.
