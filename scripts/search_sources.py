#!/usr/bin/env python3
"""Search optional live-source adapters and write structured records.

Examples:
  python scripts/search_sources.py --source dblp --query "Self-RAG" -o results.json
  python scripts/search_sources.py --source all --query "RAG evaluation" --limit 20 -o results.json
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from scripts.common import safe_cli, write_records
from sources.cache import SourceCache
from sources.errors import AdapterError
from sources.records import SourceQuery


ADAPTERS = {
    "dblp": "sources.dblp",
    "acl": "sources.acl_anthology",
    "openreview": "sources.openreview_adapter",
    "cvf": "sources.cvf",
    "arxiv": "sources.arxiv_adapter",
}


def load_adapter(name: str, cache: SourceCache, timeout: int):
    import importlib

    module = importlib.import_module(ADAPTERS[name])
    return module.get_adapter(cache=cache, timeout=timeout)


def selected_sources(value: str) -> list[str]:
    if value == "all":
        return list(ADAPTERS)
    names = [x.strip() for x in value.split(",") if x.strip()]
    unknown = [x for x in names if x not in ADAPTERS]
    if unknown:
        raise ValueError(f"Unsupported source(s): {', '.join(unknown)}")
    return names


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Search optional live-source adapters and preserve provenance.",
        epilog="Example: python scripts/search_sources.py --source dblp --query Self-RAG -o results.json",
    )
    parser.add_argument("--source", default="all", help="dblp|acl|openreview|cvf|arxiv|all or comma-separated names")
    parser.add_argument("--query", default="")
    parser.add_argument("--title", default="")
    parser.add_argument("--venue", default="")
    parser.add_argument("--year", default="")
    parser.add_argument("--limit", type=int, default=10)
    parser.add_argument("-o", "--output", default="source_search_results.json")
    parser.add_argument("--no-cache", action="store_true")
    parser.add_argument("--refresh", action="store_true")
    parser.add_argument("--timeout", type=int, default=20)
    args = parser.parse_args()

    query = SourceQuery(query=args.query, title=args.title, venue=args.venue, year=args.year, limit=args.limit)
    cache = SourceCache(enabled=not args.no_cache, refresh=args.refresh)
    output: list[dict] = []
    for source in selected_sources(args.source):
        adapter = load_adapter(source, cache, args.timeout)
        try:
            for record in adapter.search(query):
                normalized = adapter.normalize(record).to_dict()
                normalized["source_adapter"] = source
                normalized["source_record"] = record.to_dict()
                output.append(normalized)
        except AdapterError as exc:
            output.append({"source_adapter": source, "adapter_error": exc.to_dict(), "query": query.__dict__})

    write_records(output, args.output)
    print(f"Wrote {len(output)} source search records to {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(safe_cli(main))
