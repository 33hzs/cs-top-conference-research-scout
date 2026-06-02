"""Base adapter interface and shared network helpers."""

from __future__ import annotations

import json
import urllib.error
import urllib.request
from abc import ABC, abstractmethod
from html import unescape
from typing import Any

from .cache import SourceCache, cache_key, utc_now
from .errors import AdapterError
from .records import PaperRecord, ProvenanceEntry, SourceQuery, SourceRecord, VerificationResult


class SourceAdapter(ABC):
    name = "base"
    trust_level = "unknown"

    def __init__(self, cache: SourceCache | None = None, timeout: int = 20):
        self.cache = cache or SourceCache()
        self.timeout = timeout

    @abstractmethod
    def search(self, query: SourceQuery) -> list[SourceRecord]:
        raise NotImplementedError

    @abstractmethod
    def lookup(self, identifier: str) -> SourceRecord | None:
        raise NotImplementedError

    @abstractmethod
    def verify_acceptance(self, record: SourceRecord) -> VerificationResult:
        raise NotImplementedError

    @abstractmethod
    def normalize(self, record: SourceRecord) -> PaperRecord:
        raise NotImplementedError

    def provenance(
        self,
        url: str,
        verified: list[str] | None = None,
        uncertain: list[str] | None = None,
        notes: str = "",
    ) -> ProvenanceEntry:
        return ProvenanceEntry(
            source_name=self.name,
            source_url=url,
            retrieved_at=utc_now(),
            source_trust_level=self.trust_level,
            fields_verified=verified or [],
            fields_uncertain=uncertain or [],
            notes=notes,
        )

    def fetch_text(self, url: str, query_key: dict[str, Any]) -> str:
        key = cache_key(query_key | {"url": url})
        cached = self.cache.get(self.name, key)
        if cached is not None:
            return str(cached.get("raw_response", ""))
        try:
            request = urllib.request.Request(url, headers={"User-Agent": "cs-top-conference-research-scout/0.3.0-pre"})
            with urllib.request.urlopen(request, timeout=self.timeout) as response:
                text = response.read().decode("utf-8", errors="replace")
        except urllib.error.HTTPError as exc:
            category = "rate_limited" if exc.code in {429, 503} else "source_unavailable"
            raise AdapterError(category, f"{self.name} HTTP error {exc.code}: {url}", self.name) from exc
        except TimeoutError as exc:
            raise AdapterError("timeout", f"{self.name} timed out: {url}", self.name) from exc
        except OSError as exc:
            raise AdapterError("source_unavailable", f"{self.name} unavailable: {url}", self.name) from exc
        self.cache.set(self.name, key, url, query_key, text)
        return text

    def fetch_json(self, url: str, query_key: dict[str, Any]) -> dict:
        text = self.fetch_text(url, query_key)
        try:
            return json.loads(text)
        except json.JSONDecodeError as exc:
            raise AdapterError("parse_error", f"{self.name} returned invalid JSON: {url}", self.name) from exc


def clean_html_text(text: str) -> str:
    return " ".join(unescape(text).replace("\n", " ").replace("\t", " ").split())


def loose_match(a: str, b: str) -> bool:
    def norm(x: str) -> str:
        return "".join(ch.lower() for ch in x if ch.isalnum())

    na = norm(a)
    nb = norm(b)
    return bool(na and nb and (na in nb or nb in na))
