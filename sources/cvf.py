"""CVF Open Access helper for CVPR/ICCV/ECCV proceedings pages."""

from __future__ import annotations

import re
import urllib.parse

from .base import SourceAdapter, clean_html_text
from .records import PaperRecord, SourceQuery, SourceRecord, VerificationResult


class CVFAdapter(SourceAdapter):
    name = "cvf"
    trust_level = "official_proceedings"

    def search(self, query: SourceQuery) -> list[SourceRecord]:
        text = query.text()
        if not text:
            return []
        url = "https://openaccess.thecvf.com/search?" + urllib.parse.urlencode({"q": text})
        html = self.fetch_text(url, {"query": text, "year": query.year, "venue": query.venue})
        links = re.findall(r'href="([^"]+?html)"', html)
        records = []
        for link in links:
            full = urllib.parse.urljoin("https://openaccess.thecvf.com/", link)
            record = self.lookup(full)
            if record is None:
                continue
            if query.year and record.year != str(query.year):
                continue
            if query.venue and query.venue.lower() not in record.venue.lower():
                continue
            records.append(record)
            if len(records) >= query.limit:
                break
        return records

    def lookup(self, identifier: str) -> SourceRecord | None:
        url = identifier if identifier.startswith("http") else f"https://openaccess.thecvf.com/{identifier.lstrip('/')}"
        html = self.fetch_text(url, {"identifier": identifier})
        title_match = re.search(r"<dt[^>]*class=\"ptitle\"[^>]*>(.*?)</dt>|<h1[^>]*>(.*?)</h1>", html, re.S | re.I)
        raw_title = next((g for g in title_match.groups() if g), "") if title_match else ""
        title = clean_html_text(re.sub(r"<[^>]+>", " ", raw_title))
        venue, year = self._venue_year(url, html)
        paper_type = "main conference" if self._is_main_proceedings(url, html) else "uncertain_or_workshop"
        record = SourceRecord(
            source_name=self.name,
            source_url=url,
            raw={"html_excerpt": clean_html_text(html[:2000])},
            title=title,
            year=year,
            venue=venue,
            paper_type=paper_type,
            status="cvf_page",
        )
        record.provenance.append(
            self.provenance(
                url,
                verified=["title", "year", "venue", "cvf_url"] if title else ["cvf_url"],
                uncertain=["code"] if paper_type == "main conference" else ["paper_type", "accepted_status", "code"],
                notes="CVF verifies accepted main proceedings only when page context is CVPR/ICCV/ECCV main proceedings, not workshop pages.",
            )
        )
        return record

    def verify_acceptance(self, record: SourceRecord) -> VerificationResult:
        if record.paper_type == "main conference" and record.venue in {"CVPR", "ICCV", "ECCV"}:
            return VerificationResult(
                "verified",
                ["title", "year", "venue", "paper_type", "cvf_url"],
                ["code"],
                record.source_url,
                "CVF Open Access main proceedings page verifies accepted CVPR/ICCV/ECCV paper status.",
            )
        return VerificationResult(
            "uncertain",
            ["cvf_url"],
            ["accepted_status", "paper_type", "venue", "code"],
            record.source_url,
            "CVF page context is not clearly main proceedings; do not treat as accepted main conference.",
        )

    def normalize(self, record: SourceRecord) -> PaperRecord:
        result = self.verify_acceptance(record)
        return PaperRecord(
            title=record.title,
            authors=record.authors,
            year=record.year,
            venue=record.venue,
            paper_type=record.paper_type,
            acceptance_verification_status=result.status,
            official_url=record.source_url,
            cvf_url=record.source_url,
            source_records=record.provenance,
            verified_fields=result.verified_fields,
            uncertain_fields=result.uncertain_fields,
            notes=result.notes,
        )

    @staticmethod
    def _venue_year(url: str, html: str) -> tuple[str, str]:
        text = f"{url} {html}"
        venue = ""
        for v in ["CVPR", "ICCV", "ECCV"]:
            if v.lower() in text.lower():
                venue = v
                break
        year = ""
        match = re.search(r"(20\d{2})", text)
        if match:
            year = match.group(1)
        return venue, year

    @staticmethod
    def _is_main_proceedings(url: str, html: str) -> bool:
        text = f"{url} {html}".lower()
        return any(v in text for v in ["cvpr", "iccv", "eccv"]) and "workshop" not in text and "wacv" not in text


def get_adapter(**kwargs) -> CVFAdapter:
    return CVFAdapter(**kwargs)
