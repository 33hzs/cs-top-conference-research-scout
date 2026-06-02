"""Optional live-source adapters for cs-top-conference-research-scout."""

from .base import SourceAdapter, SourceQuery
from .records import PaperRecord, ProvenanceEntry, SourceRecord, VerificationResult

__all__ = [
    "PaperRecord",
    "ProvenanceEntry",
    "SourceAdapter",
    "SourceQuery",
    "SourceRecord",
    "VerificationResult",
]
