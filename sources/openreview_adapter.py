"""OpenReview adapter for explicit accepted/poster/oral status."""

from __future__ import annotations

import urllib.parse

from .base import SourceAdapter
from .records import PaperRecord, SourceQuery, SourceRecord, VerificationResult


class OpenReviewAdapter(SourceAdapter):
    name = "openreview"
    trust_level = "official_review_platform"

    def search(self, query: SourceQuery) -> list[SourceRecord]:
        text = query.text()
        if not text:
            return []
        url = "https://api2.openreview.net/notes/search?" + urllib.parse.urlencode({"term": text, "limit": query.limit})
        data = self.fetch_json(url, {"query": text, "limit": query.limit})
        notes = data.get("notes", []) or data.get("results", [])
        records = [self._record_from_note(note, f"https://openreview.net/forum?id={note.get('id', '')}") for note in notes]
        paper_records = [record for record in records if record.title]
        if paper_records:
            records = paper_records
        if query.year:
            records = [r for r in records if str(query.year) in (r.year or str(r.raw))]
        return records[: query.limit]

    def lookup(self, identifier: str) -> SourceRecord | None:
        forum_id = identifier.rsplit("=", 1)[-1] if "openreview.net" in identifier else identifier
        url = "https://api2.openreview.net/notes?" + urllib.parse.urlencode({"id": forum_id})
        data = self.fetch_json(url, {"identifier": identifier})
        notes = data.get("notes", [])
        if not notes:
            return None
        return self._record_from_note(notes[0], f"https://openreview.net/forum?id={forum_id}")

    def verify_acceptance(self, record: SourceRecord) -> VerificationResult:
        content = record.raw.get("content", {}) if isinstance(record.raw, dict) else {}

        def content_value(key: str) -> str:
            item = content.get(key, "")
            if isinstance(item, dict):
                return str(item.get("value", ""))
            return str(item)

        status_text = " ".join(
            str(x).lower()
            for x in [
                record.status,
                record.venue,
                content_value("decision"),
                content_value("status"),
                content_value("venue"),
                content_value("venueid"),
                content_value("_bibtex"),
            ]
        )
        accepted_terms = ["accepted", "accept", "poster", "oral", "spotlight"]
        rejected_terms = ["withdrawn", "rejected", "desk rejected"]
        has_acceptance = any(term in status_text for term in accepted_terms) and any(v in status_text for v in ["iclr", "neurips", "icml"])
        has_rejection = any(term in status_text for term in rejected_terms)
        if has_rejection and not has_acceptance:
            return VerificationResult("rejected", ["title"], ["accepted_status"], record.source_url, "OpenReview record indicates rejected or withdrawn status.")
        if has_acceptance:
            return VerificationResult(
                "verified",
                ["title", "venue", "status", "openreview_url"],
                ["code"],
                record.source_url,
                "OpenReview status/venue text explicitly indicates accepted/poster/oral/spotlight status.",
            )
        return VerificationResult(
            "uncertain",
            ["title", "openreview_url"],
            ["accepted_status", "venue", "paper_type"],
            record.source_url,
            "OpenReview record lacks explicit accepted/poster/oral/spotlight status; do not treat as accepted.",
        )

    def normalize(self, record: SourceRecord) -> PaperRecord:
        result = self.verify_acceptance(record)
        return PaperRecord(
            title=record.title,
            authors=record.authors,
            year=record.year,
            venue=record.venue,
            paper_type=record.paper_type or "openreview record",
            acceptance_verification_status=result.status,
            official_url=record.source_url,
            openreview_url=record.source_url,
            source_records=record.provenance,
            verified_fields=result.verified_fields,
            uncertain_fields=result.uncertain_fields,
            notes=result.notes,
        )

    def _record_from_note(self, note: dict, source_url: str) -> SourceRecord:
        content = note.get("content", {})
        def value(key: str) -> str:
            item = content.get(key, "")
            if isinstance(item, dict):
                return str(item.get("value", ""))
            return str(item)

        venue = value("venue") or value("venueid") or str(note.get("invitation", ""))
        status = value("decision") or value("status") or venue
        title = value("title")
        authors = content.get("authors", [])
        if isinstance(authors, dict):
            authors = authors.get("value", [])
        if isinstance(authors, str):
            authors = [authors]
        year = ""
        for candidate in [venue, str(note.get("cdate", "")), str(note.get("mdate", "")), str(note)]:
            for y in ["2026", "2025", "2024", "2023", "2022", "2021"]:
                if y in candidate:
                    year = y
                    break
            if year:
                break
        record = SourceRecord(
            source_name=self.name,
            source_url=source_url,
            raw=note,
            title=title,
            authors=[str(a) for a in authors],
            year=year,
            venue=venue,
            paper_type="openreview record",
            status=status,
            identifiers={"forum_id": note.get("id", "")},
        )
        record.provenance.append(
            self.provenance(
                source_url,
                verified=["title", "openreview_url"],
                uncertain=["accepted_status", "paper_type"],
                notes="OpenReview acceptance is verified only when status/venue explicitly says accepted, poster, oral, or spotlight.",
            )
        )
        return record


def get_adapter(**kwargs) -> OpenReviewAdapter:
    return OpenReviewAdapter(**kwargs)
