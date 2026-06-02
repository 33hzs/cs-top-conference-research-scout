"""DBLP adapter for venue/year/title metadata verification."""

from __future__ import annotations

import xml.etree.ElementTree as ET
import urllib.parse

from .base import SourceAdapter
from .errors import AdapterError
from .records import PaperRecord, SourceQuery, SourceRecord, VerificationResult


class DBLPAdapter(SourceAdapter):
    name = "dblp"
    trust_level = "trusted_metadata"

    def search(self, query: SourceQuery) -> list[SourceRecord]:
        text = query.text()
        if not text:
            return []
        url = "https://dblp.org/search/publ/api?" + urllib.parse.urlencode(
            {"q": text, "format": "json", "h": query.limit}
        )
        data = self.fetch_json(url, {"query": text, "limit": query.limit, "year": query.year, "venue": query.venue})
        hits = data.get("result", {}).get("hits", {}).get("hit", [])
        records: list[SourceRecord] = []
        for hit in hits:
            info = hit.get("info", {})
            year = str(info.get("year", ""))
            venue = str(info.get("venue", ""))
            if query.year and year != str(query.year):
                continue
            if query.venue and query.venue.lower() not in venue.lower():
                continue
            authors = info.get("authors", {}).get("author", [])
            if isinstance(authors, dict):
                authors = [authors]
            author_names = [str(a.get("text", a)) if isinstance(a, dict) else str(a) for a in authors]
            source_url = str(info.get("url") or hit.get("url") or "")
            record = SourceRecord(
                source_name=self.name,
                source_url=source_url,
                raw=info,
                title=str(info.get("title", "")).rstrip("."),
                authors=author_names,
                year=year,
                venue=venue,
                paper_type="metadata",
                status="metadata_verified",
                identifiers={"dblp_key": info.get("key", ""), "doi": info.get("doi", "")},
            )
            record.provenance.append(
                self.provenance(
                    source_url,
                    verified=["title", "year", "venue", "dblp_url"],
                    uncertain=["paper_type", "acceptance_status"],
                    notes="DBLP verifies bibliographic metadata; it is not full official proceedings proof when venue context is ambiguous.",
                )
            )
            records.append(record)
        return records

    def lookup(self, identifier: str) -> SourceRecord | None:
        if "dblp.org/rec/" in identifier:
            xml_url = identifier.rstrip("/").removesuffix(".html") + ".xml"
            try:
                try:
                    xml_text = self.fetch_text(xml_url, {"identifier": identifier})
                except AdapterError:
                    mirror_url = xml_url.replace("https://dblp.org/", "https://dblp.uni-trier.de/")
                    xml_text = self.fetch_text(mirror_url, {"identifier": identifier, "mirror": True})
                root = ET.fromstring(xml_text)
                entry = next(iter(root), None)
                if entry is None:
                    return None
                title = (entry.findtext("title") or "").rstrip(".")
                authors = [a.text or "" for a in entry.findall("author")]
                year = entry.findtext("year") or ""
                venue = entry.findtext("booktitle") or entry.findtext("journal") or ""
                record = SourceRecord(
                    source_name=self.name,
                    source_url=identifier,
                    raw={"dblp_xml_url": xml_url, "entry_type": entry.tag},
                    title=title,
                    authors=authors,
                    year=year,
                    venue=venue,
                    paper_type="metadata",
                    status="metadata_verified",
                    identifiers={"dblp_key": entry.attrib.get("key", "")},
                )
                record.provenance.append(
                    self.provenance(
                        identifier,
                        verified=["title", "year", "venue", "dblp_url"],
                        uncertain=["paper_type", "acceptance_status"],
                        notes="DBLP record XML verifies bibliographic metadata; it is not full official proceedings proof when venue context is ambiguous.",
                    )
                )
                return record
            except (ET.ParseError, AdapterError):
                return None
        records = self.search(SourceQuery(query=identifier, limit=1))
        return records[0] if records else None

    def verify_acceptance(self, record: SourceRecord) -> VerificationResult:
        if not record.title:
            return VerificationResult("uncertain", [], ["title", "venue", "year"], record.source_url, "DBLP record lacks title.")
        return VerificationResult(
            "partially_verified",
            ["title", "year", "venue", "dblp_url"],
            ["paper_type", "acceptance_status", "oral_poster_spotlight", "code"],
            record.source_url,
            "DBLP verifies CS bibliographic metadata but does not by itself prove full official proceedings context when ambiguous.",
        )

    def normalize(self, record: SourceRecord) -> PaperRecord:
        result = self.verify_acceptance(record)
        return PaperRecord(
            title=record.title,
            authors=record.authors,
            year=record.year,
            venue=record.venue,
            paper_type="metadata",
            acceptance_verification_status=result.status,
            dblp_url=record.source_url,
            source_records=record.provenance,
            verified_fields=result.verified_fields,
            uncertain_fields=result.uncertain_fields,
            notes=result.notes,
        )


def get_adapter(**kwargs) -> DBLPAdapter:
    return DBLPAdapter(**kwargs)
