"""ACL Anthology helper for ACL/EMNLP/NAACL paper verification."""

from __future__ import annotations

import re
import urllib.parse

from .base import SourceAdapter, clean_html_text
from .records import PaperRecord, SourceQuery, SourceRecord, VerificationResult


class ACLAnthologyAdapter(SourceAdapter):
    name = "acl"
    trust_level = "official_proceedings"

    def search(self, query: SourceQuery) -> list[SourceRecord]:
        text = query.text()
        if not text:
            return []
        url = "https://aclanthology.org/search/?" + urllib.parse.urlencode({"q": text})
        html = self.fetch_text(url, {"query": text, "year": query.year, "venue": query.venue})
        links = re.findall(r'href="(/20\d{2}\.[^"]+?)"', html)
        seen = set()
        records = []
        for link in links:
            if link in seen:
                continue
            seen.add(link)
            record = self.lookup("https://aclanthology.org" + link)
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
        url = identifier if identifier.startswith("http") else f"https://aclanthology.org/{identifier.strip('/')}/"
        html = self.fetch_text(url, {"identifier": identifier})
        title_match = re.search(r"<h1[^>]*>(.*?)</h1>|<h2[^>]*id=['\"]?title['\"]?[^>]*>(.*?)</h2>", html, re.S | re.I)
        if not title_match:
            title_match = re.search(r'<meta[^>]+name=["\']citation_title["\'][^>]+content=["\']([^"\']+)["\']', html, re.S | re.I)
        raw_title = next((g for g in title_match.groups() if g), "") if title_match else ""
        title = clean_html_text(re.sub(r"<[^>]+>", " ", raw_title)) if raw_title else ""
        authors = re.findall(r'<meta[^>]+name=["\']citation_author["\'][^>]+content=["\']([^"\']+)["\']', html, re.I)
        venue_match = re.search(r"(?i)(ACL|EMNLP|NAACL|Findings of [^<]+|Proceedings of [^<]+)", html)
        anthology_id = re.search(r"/(20\d{2}\.[^/]+)/?", url)
        key = anthology_id.group(1) if anthology_id else ""
        year_match = re.search(r"(20\d{2})", key or html)
        venue = self._venue_from_key_or_html(key, html, venue_match.group(0) if venue_match else "")
        paper_type = self._paper_type_from_key_or_html(key, html)
        record = SourceRecord(
            source_name=self.name,
            source_url=url,
            raw={"html_excerpt": clean_html_text(html[:2000]), "anthology_id": key},
            title=title,
            authors=authors,
            year=year_match.group(1) if year_match else "",
            venue=venue,
            paper_type=paper_type,
            status="official_anthology_page",
            identifiers={"anthology_id": key},
        )
        record.provenance.append(
            self.provenance(
                url,
                verified=["title", "year", "venue", "paper_type", "acl_url"],
                uncertain=["code"],
                notes="ACL Anthology verifies ACL-family venue/page metadata. Findings and demo tracks remain explicitly labeled.",
            )
        )
        return record

    def verify_acceptance(self, record: SourceRecord) -> VerificationResult:
        if not record.source_url or not record.title:
            return VerificationResult("uncertain", [], ["title", "venue", "paper_type"], record.source_url, "ACL page could not be parsed.")
        if "findings" in record.paper_type.lower() or "demo" in record.paper_type.lower():
            return VerificationResult(
                "partially_verified",
                ["title", "year", "venue", "paper_type", "acl_url"],
                ["main_conference_status", "code"],
                record.source_url,
                "ACL Anthology page is verified, but this is not a main-conference research paper.",
            )
        return VerificationResult(
            "verified",
            ["title", "year", "venue", "paper_type", "acl_url"],
            ["code"],
            record.source_url,
            "ACL Anthology official page verifies ACL-family paper metadata and type.",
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
            acl_url=record.source_url,
            source_records=record.provenance,
            verified_fields=result.verified_fields,
            uncertain_fields=result.uncertain_fields,
            notes=result.notes,
        )

    @staticmethod
    def _paper_type_from_key_or_html(key: str, html: str) -> str:
        text = f"{key} {html}".lower()
        if "findings" in text:
            return "findings"
        if "demo" in text:
            return "demo"
        if "srw" in text or "student" in text:
            return "student research workshop"
        return "main conference"

    @staticmethod
    def _venue_from_key_or_html(key: str, html: str, fallback: str) -> str:
        text = f"{key} {html}".lower()
        if "emnlp" in text:
            return "EMNLP"
        if "naacl" in text:
            return "NAACL"
        if "acl" in text:
            return "ACL"
        return fallback


def get_adapter(**kwargs) -> ACLAnthologyAdapter:
    return ACLAnthologyAdapter(**kwargs)
