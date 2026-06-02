#!/usr/bin/env python3
"""Fixture-based adapter tests with no live network."""

from __future__ import annotations

import json
from pathlib import Path
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from sources.acl_anthology import ACLAnthologyAdapter
from sources.arxiv_adapter import ArxivAdapter
from sources.cache import SourceCache
from sources.cvf import CVFAdapter
from sources.dblp import DBLPAdapter
from sources.openreview_adapter import OpenReviewAdapter
from sources.records import SourceQuery, SourceRecord


FIXTURES = Path(__file__).resolve().parent / "fixtures"


class FixtureDBLP(DBLPAdapter):
    def fetch_json(self, url, query_key):
        return json.loads((FIXTURES / "dblp_search_result.json").read_text(encoding="utf-8"))


class FixtureACL(ACLAnthologyAdapter):
    def fetch_text(self, url, query_key):
        return (FIXTURES / "acl_anthology_page.html").read_text(encoding="utf-8")


class FixtureOpenReview(OpenReviewAdapter):
    def fetch_json(self, url, query_key):
        return json.loads((FIXTURES / "openreview_forum.json").read_text(encoding="utf-8"))


class FixtureCVF(CVFAdapter):
    def fetch_text(self, url, query_key):
        return (FIXTURES / "cvf_paper_page.html").read_text(encoding="utf-8")


class FixtureArxiv(ArxivAdapter):
    def fetch_text(self, url, query_key):
        return (FIXTURES / "arxiv_entry.xml").read_text(encoding="utf-8")


def assert_true(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def main() -> int:
    cache = SourceCache(enabled=False)

    dblp = FixtureDBLP(cache=cache)
    dblp_record = dblp.search(SourceQuery(query="Synthetic RAG Evaluation Paper"))[0]
    dblp_paper = dblp.normalize(dblp_record)
    assert_true(dblp_paper.acceptance_verification_status == "partially_verified", "DBLP must be metadata/partial verification only")
    assert_true(dblp_paper.year == "2024" and dblp_paper.venue == "NAACL", "DBLP year/venue extraction failed")

    acl = FixtureACL(cache=cache)
    acl_record = acl.lookup("2024.naacl-long.20")
    assert_true(acl_record is not None, "ACL fixture lookup failed")
    acl_paper = acl.normalize(acl_record)
    assert_true(acl_paper.acceptance_verification_status == "verified", "ACL main paper should verify")
    assert_true(acl_paper.paper_type == "main conference", "ACL main paper type not detected")

    openreview = FixtureOpenReview(cache=cache)
    openreview_record = openreview.lookup("synthetic123")
    assert_true(openreview_record is not None, "OpenReview fixture lookup failed")
    openreview_paper = openreview.normalize(openreview_record)
    assert_true(openreview_paper.acceptance_verification_status == "verified", "Explicit OpenReview accept/poster should verify")
    ambiguous_openreview = SourceRecord(
        source_name="openreview",
        source_url="https://openreview.net/forum?id=ambiguous",
        raw={"content": {"venue": {"value": "ICLR 2024 Conference"}}},
        title="Synthetic Ambiguous OpenReview Paper",
        year="2024",
        venue="ICLR 2024 Conference",
        status="ICLR 2024 Conference",
    )
    ambiguous_result = openreview.verify_acceptance(ambiguous_openreview)
    assert_true(ambiguous_result.status == "uncertain", "OpenReview conference context without explicit acceptance must remain uncertain")

    cvf = FixtureCVF(cache=cache)
    cvf_record = cvf.lookup("https://openaccess.thecvf.com/content/CVPR2024/html/Example.html")
    assert_true(cvf_record is not None, "CVF fixture lookup failed")
    cvf_paper = cvf.normalize(cvf_record)
    assert_true(cvf_paper.acceptance_verification_status == "verified", "CVF main proceedings page should verify")

    arxiv = FixtureArxiv(cache=cache)
    arxiv_record = arxiv.lookup("2401.00001")
    assert_true(arxiv_record is not None, "arXiv fixture lookup failed")
    arxiv_paper = arxiv.normalize(arxiv_record)
    assert_true(arxiv_paper.acceptance_verification_status == "preprint_only", "arXiv must remain preprint_only")
    assert_true("accepted_status" in arxiv_paper.uncertain_fields, "arXiv must not verify accepted status")

    with tempfile.TemporaryDirectory() as tmp:
        cache = SourceCache(root=Path(tmp), enabled=True, refresh=False)
        cache.set("fixture", "abc", "https://example.org", {"q": "x"}, {"ok": True})
        assert_true(cache.get("fixture", "abc") is not None, "Cache hit failed")
        assert_true(cache.get("fixture", "missing") is None, "Cache miss failed")
        no_cache = SourceCache(root=Path(tmp), enabled=False)
        no_cache.set("fixture", "nope", "https://example.org", {}, {})
        assert_true(not (Path(tmp) / "fixture" / "nope.json").exists(), "--no-cache behavior should avoid writes")
        refresh_cache = SourceCache(root=Path(tmp), enabled=True, refresh=True)
        assert_true(refresh_cache.get("fixture", "abc") is None, "--refresh should bypass existing cache")

    print("PASS: adapter fixture tests completed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
