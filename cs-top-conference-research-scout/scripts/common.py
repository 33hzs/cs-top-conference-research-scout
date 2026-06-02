"""Shared utilities for cs-top-conference-research-scout helper scripts.

The helpers use only the Python standard library and operate on local files.
They intentionally avoid network access and destructive operations.
"""

from __future__ import annotations

import csv
import json
import sys
from pathlib import Path
from typing import Any


def read_records(path: str) -> list[dict[str, Any]]:
    """Read JSON, JSONL, CSV, or simple Markdown table records."""
    p = Path(path)
    if not p.exists():
        raise FileNotFoundError(f"Input file not found: {path}")
    text = p.read_text(encoding="utf-8-sig")
    suffix = p.suffix.lower()
    if suffix == ".json":
        data = json.loads(text)
        if isinstance(data, dict):
            data = data.get("records") or data.get("papers") or data.get("ideas") or data.get("gaps") or [data]
        if not isinstance(data, list):
            raise ValueError("JSON input must be a list or object containing records/papers/ideas/gaps")
        return [dict(x) for x in data]
    if suffix == ".jsonl":
        records = []
        for line_no, line in enumerate(text.splitlines(), 1):
            if not line.strip():
                continue
            try:
                records.append(json.loads(line))
            except json.JSONDecodeError as exc:
                raise ValueError(f"Invalid JSONL at line {line_no}: {exc}") from exc
        return records
    if suffix == ".csv":
        with p.open(newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            if not reader.fieldnames:
                raise ValueError("CSV input has no header row")
            return [dict(row) for row in reader]
    if suffix in {".md", ".markdown"}:
        return parse_markdown_table(text)
    raise ValueError(f"Unsupported input type: {suffix}")


def write_records(records: list[dict[str, Any]], path: str) -> None:
    """Write records as JSON or CSV based on extension."""
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    if p.suffix.lower() == ".csv":
        fields = sorted({k for row in records for k in row})
        with p.open("w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=fields)
            writer.writeheader()
            writer.writerows(records)
        return
    p.write_text(json.dumps(records, indent=2, ensure_ascii=False), encoding="utf-8")


def parse_markdown_table(text: str) -> list[dict[str, str]]:
    """Parse the first GitHub-style Markdown table in text."""
    lines = [line.strip() for line in text.splitlines() if line.strip().startswith("|")]
    if len(lines) < 2:
        return []
    headers = [h.strip() for h in lines[0].strip("|").split("|")]
    rows: list[dict[str, str]] = []
    for line in lines[2:]:
        cells = [c.strip() for c in line.strip("|").split("|")]
        if len(cells) < len(headers):
            cells.extend([""] * (len(headers) - len(cells)))
        if len(cells) > len(headers):
            cells = cells[: len(headers)]
        rows.append(dict(zip(headers, cells)))
    return rows


def num(value: Any, default: float = 0.0) -> float:
    """Convert a value to float with a safe default."""
    try:
        if value is None or value == "":
            return default
        return float(value)
    except (TypeError, ValueError):
        return default


def clamp(value: float, low: float = 0.0, high: float = 100.0) -> float:
    return max(low, min(high, value))


def safe_cli(fn) -> int:
    """Run a CLI main function with concise, non-traceback errors."""
    try:
        return fn()
    except (FileNotFoundError, ValueError, json.JSONDecodeError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2
