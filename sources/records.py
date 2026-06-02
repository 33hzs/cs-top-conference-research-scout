"""Shared records for optional source adapters."""

from __future__ import annotations

from dataclasses import asdict, dataclass, field


@dataclass
class SourceQuery:
    query: str = ""
    title: str = ""
    venue: str = ""
    year: str = ""
    limit: int = 10

    def text(self) -> str:
        return self.title or self.query


@dataclass
class ProvenanceEntry:
    source_name: str
    source_url: str
    retrieved_at: str
    source_trust_level: str
    fields_verified: list[str] = field(default_factory=list)
    fields_uncertain: list[str] = field(default_factory=list)
    notes: str = ""

    def to_dict(self) -> dict:
        return asdict(self)


@dataclass
class SourceRecord:
    source_name: str
    source_url: str
    raw: dict
    title: str = ""
    authors: list[str] = field(default_factory=list)
    year: str = ""
    venue: str = ""
    paper_type: str = ""
    status: str = ""
    identifiers: dict = field(default_factory=dict)
    provenance: list[ProvenanceEntry] = field(default_factory=list)

    def to_dict(self) -> dict:
        data = asdict(self)
        data["provenance"] = [p.to_dict() for p in self.provenance]
        return data


@dataclass
class VerificationResult:
    status: str
    verified_fields: list[str] = field(default_factory=list)
    uncertain_fields: list[str] = field(default_factory=list)
    evidence_url: str = ""
    notes: str = ""

    def to_dict(self) -> dict:
        return asdict(self)


@dataclass
class PaperRecord:
    paper_id: str = ""
    title: str = ""
    authors: list[str] = field(default_factory=list)
    year: str = ""
    venue: str = ""
    paper_type: str = ""
    acceptance_verification_status: str = "uncertain"
    official_url: str = ""
    dblp_url: str = ""
    acl_url: str = ""
    openreview_url: str = ""
    cvf_url: str = ""
    arxiv_url: str = ""
    source_records: list[ProvenanceEntry] = field(default_factory=list)
    verified_fields: list[str] = field(default_factory=list)
    uncertain_fields: list[str] = field(default_factory=list)
    notes: str = ""

    def to_dict(self) -> dict:
        data = asdict(self)
        data["source_records"] = [p.to_dict() for p in self.source_records]
        return data


def paper_record_from_dict(row: dict) -> PaperRecord:
    """Create a PaperRecord from a loose local record without dropping fields."""
    authors = row.get("authors") or row.get("Authors") or []
    if isinstance(authors, str):
        authors = [a.strip() for a in authors.replace(" and ", ";").split(";") if a.strip()]
    return PaperRecord(
        paper_id=str(row.get("paper_id") or row.get("Paper ID") or row.get("id") or ""),
        title=str(row.get("title") or row.get("Title") or ""),
        authors=authors,
        year=str(row.get("year") or row.get("Year") or ""),
        venue=str(row.get("venue") or row.get("Venue") or ""),
        paper_type=str(row.get("paper_type") or row.get("Paper type") or ""),
        acceptance_verification_status=str(
            row.get("acceptance_verification_status")
            or row.get("verification_status")
            or row.get("Verification status")
            or "uncertain"
        ),
        official_url=str(row.get("official_url") or row.get("Official URL") or ""),
        dblp_url=str(row.get("dblp_url") or ""),
        acl_url=str(row.get("acl_url") or ""),
        openreview_url=str(row.get("openreview_url") or ""),
        cvf_url=str(row.get("cvf_url") or ""),
        arxiv_url=str(row.get("arxiv_url") or row.get("arXiv URL") or ""),
        verified_fields=list(row.get("verified_fields") or []),
        uncertain_fields=list(row.get("uncertain_fields") or []),
        notes=str(row.get("notes") or row.get("Notes") or ""),
    )
