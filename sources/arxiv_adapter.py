"""arXiv adapter: preprint support only, never acceptance verification."""

from __future__ import annotations

import urllib.parse
import xml.etree.ElementTree as ET

from .base import SourceAdapter
from .records import PaperRecord, SourceQuery, SourceRecord, VerificationResult


ATOM = "{http://www.w3.org/2005/Atom}"


class ArxivAdapter(SourceAdapter):
    name = "arxiv"
    trust_level = "preprint_only"

    def search(self, query: SourceQuery) -> list[SourceRecord]:
        text = query.text()
        if not text:
            return []
        url = "https://export.arxiv.org/api/query?" + urllib.parse.urlencode(
            {"search_query": f"all:{text}", "start": 0, "max_results": query.limit}
        )
        xml_text = self.fetch_text(url, {"query": text, "limit": query.limit})
        return self._records_from_xml(xml_text, url)

    def lookup(self, identifier: str) -> SourceRecord | None:
        arxiv_id = identifier.rsplit("/", 1)[-1].replace("abs/", "")
        url = "https://export.arxiv.org/api/query?" + urllib.parse.urlencode({"id_list": arxiv_id})
        xml_text = self.fetch_text(url, {"identifier": identifier})
        records = self._records_from_xml(xml_text, url)
        return records[0] if records else None

    def verify_acceptance(self, record: SourceRecord) -> VerificationResult:
        return VerificationResult(
            "preprint_only",
            ["title", "authors", "arxiv_url"],
            ["accepted_status", "venue", "paper_type"],
            record.source_url,
            "arXiv verifies preprint metadata only and must never be used to verify accepted conference status.",
        )

    def normalize(self, record: SourceRecord) -> PaperRecord:
        result = self.verify_acceptance(record)
        return PaperRecord(
            title=record.title,
            authors=record.authors,
            year=record.year,
            venue="arXiv",
            paper_type="preprint",
            acceptance_verification_status=result.status,
            arxiv_url=record.source_url,
            source_records=record.provenance,
            verified_fields=result.verified_fields,
            uncertain_fields=result.uncertain_fields,
            notes=result.notes,
        )

    def _records_from_xml(self, xml_text: str, request_url: str) -> list[SourceRecord]:
        root = ET.fromstring(xml_text)
        records = []
        for entry in root.findall(f"{ATOM}entry"):
            title = " ".join((entry.findtext(f"{ATOM}title") or "").split())
            url = entry.findtext(f"{ATOM}id") or request_url
            authors = [a.findtext(f"{ATOM}name") or "" for a in entry.findall(f"{ATOM}author")]
            published = entry.findtext(f"{ATOM}published") or ""
            year = published[:4]
            arxiv_id = url.rsplit("/", 1)[-1]
            record = SourceRecord(
                source_name=self.name,
                source_url=url,
                raw={"published": published, "request_url": request_url},
                title=title,
                authors=authors,
                year=year,
                venue="arXiv",
                paper_type="preprint",
                status="preprint_only",
                identifiers={"arxiv_id": arxiv_id},
            )
            record.provenance.append(
                self.provenance(
                    url,
                    verified=["title", "authors", "arxiv_url"],
                    uncertain=["accepted_status", "venue"],
                    notes="arXiv is preprint-only support; it cannot verify conference acceptance.",
                )
            )
            records.append(record)
        return records


def get_adapter(**kwargs) -> ArxivAdapter:
    return ArxivAdapter(**kwargs)
