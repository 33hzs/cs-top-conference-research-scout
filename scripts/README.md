# Scripts

These Python 3 helper scripts are optional local utilities. They use only the standard library.

## Safety

- No paid APIs
- Existing scoring/reporting helpers make no network calls
- Optional v0.3.0-pre adapter scripts may call public no-key source endpoints
- No uploads
- No destructive operations
- No secret-file access

## Typical Flow

```bash
python scripts/normalize_papers.py raw_papers.csv -o normalized_papers.json
python scripts/score_papers.py normalized_papers.json -o scored_papers.json
python scripts/score_gaps.py gaps.json -o scored_gaps.json
python scripts/deduplicate_ideas.py idea_seeds.json -o merged_ideas.json
python scripts/score_ideas.py merged_ideas.json -o ranked_ideas.json
python scripts/build_ppt_outline.py --papers scored_papers.json --gaps scored_gaps.json --ideas ranked_ideas.json -o slides_outline.md
python scripts/export_markdown_report.py --papers scored_papers.json --gaps scored_gaps.json --ideas ranked_ideas.json -o final_report.md
```

## Optional Adapter Flow

v0.3.0-pre adds optional live-source adapter scripts. They use public no-key sources and preserve provenance. They are not required for the v0.2.0 controlled workflow.

```bash
python scripts/search_sources.py --source dblp --query "Self-RAG" -o source_results.json
python scripts/verify_papers.py candidate_papers.json --sources dblp,acl,openreview,cvf -o verified_papers.json
python scripts/enrich_papers.py candidate_papers.json --sources dblp,arxiv -o enriched_papers.json
```

Cache controls:

- Default: read/write `.cache/source_adapters/`
- `--no-cache`: do not read or write cache
- `--refresh`: bypass existing cache and overwrite cache

arXiv remains preprint-only. Semantic Scholar and OpenAlex are deferred.

## Help

Every executable script supports `--help`.

```bash
python scripts/normalize_papers.py --help
python scripts/score_papers.py --help
python scripts/score_gaps.py --help
python scripts/deduplicate_ideas.py --help
python scripts/score_ideas.py --help
python scripts/build_ppt_outline.py --help
python scripts/export_markdown_report.py --help
python scripts/search_sources.py --help
python scripts/verify_papers.py --help
python scripts/enrich_papers.py --help
```

## Provenance

Paper normalization preserves provenance fields including `source_name`, `source_url`, `retrieval_date`, `official_url`, `arxiv_url`, `code_url`, `verified_fields`, `uncertain_fields`, and `verification_status`.

Code links are initialized as `unverified` unless the input already includes a checked `code_verification_status`.

Gap scoring adds `support_count`, `evidence_backed`, and `gap_warning` so unsupported or one-paper gaps are not over-ranked.

Idea deduplication uses token overlap only and adds `manual_review_required` plus `deduplication_method`; it does not claim semantic deduplication.

## Malformed Inputs

Scripts fail safely with a concise error message and non-zero exit code for missing files, unsupported file types, malformed JSON/JSONL, and CSV files without headers.
