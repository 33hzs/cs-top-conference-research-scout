"""Adapter error categories and soft-failure helpers."""

from __future__ import annotations

from dataclasses import dataclass


ERROR_CATEGORIES = {
    "source_unavailable",
    "rate_limited",
    "timeout",
    "parse_error",
    "ambiguous_match",
    "no_match",
    "conflicting_sources",
    "unsupported_source",
    "preprint_only",
}


@dataclass
class AdapterError(Exception):
    """Non-fatal adapter error used for provenance and CLI diagnostics."""

    category: str
    message: str
    source_name: str = ""

    def __post_init__(self) -> None:
        if self.category not in ERROR_CATEGORIES:
            self.category = "source_unavailable"
        super().__init__(self.message)

    def to_dict(self) -> dict:
        return {
            "category": self.category,
            "message": self.message,
            "source_name": self.source_name,
        }
