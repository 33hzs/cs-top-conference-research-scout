"""Local JSON cache for optional source adapters."""

from __future__ import annotations

import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


ADAPTER_VERSION = "0.3.0-pre"
DEFAULT_CACHE_ROOT = Path(".cache") / "source_adapters"


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


def cache_key(parts: dict[str, Any]) -> str:
    payload = json.dumps(parts, sort_keys=True, ensure_ascii=False)
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()


class SourceCache:
    """Small read-through JSON cache.

    Cache records do not contain secrets. They include request/provenance
    metadata so users can judge freshness.
    """

    def __init__(self, root: str | Path = DEFAULT_CACHE_ROOT, enabled: bool = True, refresh: bool = False):
        self.root = Path(root)
        self.enabled = enabled
        self.refresh = refresh

    def path_for(self, adapter: str, key: str) -> Path:
        return self.root / adapter / f"{key}.json"

    def get(self, adapter: str, key: str) -> dict | None:
        if not self.enabled or self.refresh:
            return None
        path = self.path_for(adapter, key)
        if not path.exists():
            return None
        try:
            return json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            return None

    def set(self, adapter: str, key: str, request_url: str, query: dict, raw_response: Any) -> None:
        if not self.enabled:
            return
        path = self.path_for(adapter, key)
        path.parent.mkdir(parents=True, exist_ok=True)
        record = {
            "adapter": adapter,
            "adapter_version": ADAPTER_VERSION,
            "query": query,
            "request_url": request_url,
            "retrieved_at": utc_now(),
            "status": "ok",
            "raw_response": raw_response,
        }
        path.write_text(json.dumps(record, indent=2, ensure_ascii=False), encoding="utf-8")
