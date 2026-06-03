#!/usr/bin/env python3
"""Fixture-based tests for the local record/provenance validator."""

from __future__ import annotations

import json
from pathlib import Path
import subprocess
import sys
import tempfile


ROOT = Path(__file__).resolve().parents[1]
VALIDATOR = ROOT / "scripts" / "validate_records.py"


def run_validator(path: Path, *args: str) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, str(VALIDATOR), str(path), *args],
        cwd=ROOT,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )


def write_json(path: Path, records: list[dict]) -> None:
    path.write_text(json.dumps(records, indent=2), encoding="utf-8")


def assert_true(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def main() -> int:
    live_records = ROOT / "tests" / "adapter_live_smoke" / "adapter_live_smoke_records.json"
    scored_records = ROOT / "tests" / "adapter_workflow_integration" / "adapter_workflow_scored_papers.json"

    live = run_validator(live_records)
    assert_true(live.returncode == 0, f"Live smoke records should validate: {live.stdout} {live.stderr}")

    scored = run_validator(scored_records, "--format", "json")
    assert_true(scored.returncode == 0, f"Scored workflow records should validate: {scored.stdout} {scored.stderr}")
    scored_result = json.loads(scored.stdout)
    assert_true(scored_result["error_count"] == 0, "Scored workflow records should not contain validation errors")

    records = json.loads(scored_records.read_text(encoding="utf-8"))
    by_id = {row["paper_id"]: row for row in records}
    assert_true(by_id["INT-BEIR"]["acceptance_verification_status"] == "partially_verified", "DBLP metadata record must stay partially_verified")
    assert_true(by_id["INT-ARXIV-ONLY"]["acceptance_verification_status"] == "preprint_only", "arXiv-only record must stay preprint_only")
    assert_true(by_id["INT-ACL-FINDINGS"]["paper_type"] == "findings", "ACL Findings record must remain non-main")

    with tempfile.TemporaryDirectory() as tmp:
        tmp_path = Path(tmp)

        missing_provenance = tmp_path / "missing_provenance.json"
        write_json(
            missing_provenance,
            [
                {
                    "title": "Partial Record",
                    "year": "2024",
                    "venue": "Unknown",
                    "paper_type": "uncertain",
                    "acceptance_verification_status": "uncertain",
                    "verified_fields": ["title"],
                    "uncertain_fields": ["venue", "paper_type"],
                    "notes": "Synthetic partial record.",
                }
            ],
        )
        default_missing = run_validator(missing_provenance)
        assert_true(default_missing.returncode == 0, "Missing provenance should warn, not fail, in default mode")
        assert_true("source_records" in default_missing.stdout, "Missing provenance warning should be human-readable")

        strict_missing = run_validator(missing_provenance, "--strict")
        assert_true(strict_missing.returncode != 0, "Strict mode should fail on missing provenance")

        strict_allowed = run_validator(missing_provenance, "--strict", "--allow-partial")
        assert_true(strict_allowed.returncode == 0, "--allow-partial should permit labeled partial records in strict workflows")

        bad_arxiv = tmp_path / "bad_arxiv.json"
        arxiv_row = dict(by_id["INT-ARXIV-ONLY"])
        arxiv_row["acceptance_verification_status"] = "verified"
        arxiv_row["paper_type"] = "main conference"
        write_json(bad_arxiv, [arxiv_row])
        bad_arxiv_result = run_validator(bad_arxiv)
        assert_true(bad_arxiv_result.returncode != 0, "arXiv-only accepted/main conference upgrade must fail")

        bad_dblp = tmp_path / "bad_dblp.json"
        dblp_row = dict(by_id["INT-BEIR"])
        dblp_row["acceptance_verification_status"] = "verified"
        write_json(bad_dblp, [dblp_row])
        bad_dblp_result = run_validator(bad_dblp, "--format", "json")
        assert_true(bad_dblp_result.returncode == 0, "DBLP full-verification misuse should warn rather than fail")
        warnings = json.loads(bad_dblp_result.stdout)["warnings"]
        assert_true(any("DBLP metadata-only" in item["message"] for item in warnings), "DBLP warning should be emitted")

    print("PASS: record validation tests completed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
