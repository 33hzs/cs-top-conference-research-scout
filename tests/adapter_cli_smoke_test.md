# Adapter CLI Smoke Test

These commands should run without API keys. Live network access is optional and failures should be soft, preserving partial results or adapter warnings.

The repository also includes a small adapter-assisted live smoke example under `tests/adapter_live_smoke/`. Treat it as a sanity check for known-paper behavior, not exhaustive adapter validation. Default validation remains fixture-based through `python tests/run_adapter_fixture_tests.py` so CI/local checks do not require live network access.

```bash
python scripts/search_sources.py --source arxiv --query "retrieval augmented generation" --limit 1 --no-cache -o tmp/source_results.json
python scripts/verify_papers.py tmp/candidates.json --sources arxiv --no-cache -o tmp/verified.json
python scripts/enrich_papers.py tmp/candidates.json --sources dblp,arxiv --no-cache -o tmp/enriched.json
```

Expected behavior:

- `--help` works for every adapter CLI.
- `--no-cache` does not create `.cache/source_adapters/`.
- arXiv records remain `preprint_only`.
- Adapter failures are represented as warnings or error records, not fabricated paper metadata.
