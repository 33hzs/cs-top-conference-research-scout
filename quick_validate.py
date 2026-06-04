#!/usr/bin/env python3
"""Quick repository validation for cs-top-conference-research-scout.

This script checks release-critical files and controlled demo structure. It does
not run literature searches, inspect private data, call APIs, or modify files.

Usage:
    python quick_validate.py
"""

from __future__ import annotations

from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parent


REQUIRED_FILES = [
    "SKILL.md",
    "README.md",
    "README.zh-CN.md",
    "LICENSE",
    "SECURITY.md",
    "CONTRIBUTING.md",
    "CHANGELOG.md",
    "RELEASE_CHECKLIST.md",
    "RELEASE_NOTES_v0.5.0_DRAFT.md",
    "FINAL_RELEASE_READINESS_v0.5.0.md",
    "VERSION",
    ".gitignore",
    "docs/README.md",
    "docs/GITHUB_QUICKSTART.md",
    "docs/USAGE_GUIDE.md",
    "docs/ONE_STEP_RESEARCH_TO_PPT.md",
    "docs/PAPER_LEARNING_DIGEST_MODE.md",
    "docs/WORKFLOW_OVERVIEW.md",
    "docs/VALIDATION_GUIDE.md",
    "sources/__init__.py",
    "sources/base.py",
    "sources/records.py",
    "sources/cache.py",
    "sources/errors.py",
    "sources/dblp.py",
    "sources/acl_anthology.py",
    "sources/openreview_adapter.py",
    "sources/cvf.py",
    "sources/arxiv_adapter.py",
    "scripts/search_sources.py",
    "scripts/verify_papers.py",
    "scripts/enrich_papers.py",
    "scripts/validate_records.py",
    "references/live_source_adapter_policy.md",
    "references/provenance_schema.md",
    "tests/adapter_mvp_test_plan.md",
    "tests/adapter_cli_smoke_test.md",
    "tests/record_validation_test_plan.md",
    "tests/record_validation_smoke_test.md",
    "tests/run_record_validation_tests.py",
    "tests/report_generation_hardening/README.md",
    "tests/report_generation_hardening/report_generation_input.json",
    "tests/report_generation_hardening/report_generation_output.md",
    "tests/report_generation_hardening/report_generation_expected_checks.md",
    "tests/ppt_outline_hardening/README.md",
    "tests/ppt_outline_hardening/ppt_outline_input_papers.json",
    "tests/ppt_outline_hardening/ppt_outline_input_gaps.json",
    "tests/ppt_outline_hardening/ppt_outline_input_ideas.json",
    "tests/ppt_outline_hardening/ppt_outline_output.md",
    "tests/ppt_outline_hardening/ppt_outline_expected_checks.md",
    "tests/adapter_live_smoke/adapter_live_smoke_report.md",
    "tests/adapter_workflow_integration/README.md",
    "tests/adapter_workflow_integration/adapter_workflow_report.md",
    "tests/adapter_workflow_integration/adapter_workflow_scored_papers.json",
    "tests/run_adapter_fixture_tests.py",
    "tests/fixtures/dblp_search_result.json",
    "tests/fixtures/acl_anthology_page.html",
    "tests/fixtures/openreview_forum.json",
    "tests/fixtures/cvf_paper_page.html",
    "tests/fixtures/arxiv_entry.xml",
    "examples/adapter_assisted_literature_scout_prompt.md",
    "examples/verified_rag_reliability_scout_prompt.md",
    "examples/medical_image_classification_adapter_prompt.md",
    "examples/report_and_ppt_outline_prompt.md",
    "examples/no_adapter_offline_workflow_prompt.md",
    "examples/one_step_research_to_ppt_prompt.md",
    "examples/paper_learning_digest_prompt.md",
    "templates/paper_method_card.md",
    "templates/main_figure_analysis_card.md",
    "templates/paper_to_gap_matrix.md",
    "templates/method_taxonomy_table.md",
    "templates/deep_learning_digest_report.md",
    "templates/candidate_paper_list.md",
    "templates/markdown_learning_digest_quality_checklist.md",
    "templates/figure_source_table.md",
    "templates/ideas_with_paper_links.md",
    "templates/source_coverage_checklist.md",
    "examples/demo_outputs/README.md",
    "examples/demo_outputs/medical_image_classification_demo/README.md",
    "examples/demo_outputs/medical_image_classification_demo/medical_image_classification_demo_report.md",
    "examples/demo_outputs/medical_image_classification_demo/medical_image_classification_candidate_papers.md",
    "examples/demo_outputs/medical_image_classification_demo/medical_image_classification_gap_evidence_matrix.md",
    "examples/demo_outputs/medical_image_classification_demo/medical_image_classification_ideas.md",
    "examples/demo_outputs/medical_image_classification_demo/medical_image_classification_demo_audit.md",
    "examples/demo_outputs/rag_reliability_demo/README.md",
    "examples/demo_outputs/rag_reliability_demo/rag_reliability_demo_report.md",
    "examples/demo_outputs/rag_reliability_demo/rag_reliability_candidate_papers.md",
    "examples/demo_outputs/rag_reliability_demo/rag_reliability_gap_evidence_matrix.md",
    "examples/demo_outputs/rag_reliability_demo/rag_reliability_ideas.md",
    "examples/demo_outputs/rag_reliability_demo/rag_reliability_demo_audit.md",
]


REQUIRED_TEXT = {
    "VERSION": ["0.5.0"],
    "README.md": [
        "[English](README.md) | [简体中文](README.zh-CN.md)",
        "CS TopConf Research Scout",
        "From research topics to verified papers",
        "Version](https://img.shields.io/badge/version-v0.5.0",
        "License",
        "Not a live search engine",
        "Not a publication-ready literature review generator",
        "What This Project Is",
        "What This Project Is Not",
        "Adapter MVP",
        "Semantic Scholar / OpenAlex",
        "Markdown report",
        "PPT outline",
        "v0.5.0",
        "Usage guide",
        "One-Step Quick Start",
        "select at least 10 core papers if enough verified papers exist",
        "v0.5.0 release notes",
        "Feature Matrix",
        "Trust Model And Evidence Hygiene",
        "Learning Digest Mode",
        "Input Layer",
        "Evidence Layer",
        "Synthesis Layer",
        "Deliverable Layer",
        "trust guard",
        "FAQ",
    ],
    "README.zh-CN.md": [
        "CS 顶会科研选题助手",
        "从研究方向到顶会论文池、Research Gap、Idea 排名与组会 PPT 大纲的一站式 Agent Skill",
        "一站式",
        "可信边界",
        "证据卫生",
        "工作流图",
        "功能矩阵",
        "常见问题",
        "arXiv-only",
        "preprint_only",
        "Paper-Centric Learning Digest Mode",
    ],
    "SKILL.md": [
        "One-Step Research-to-PPT Mode",
        "Paper-Centric Learning Digest Mode",
        "Paper-Centric Deep Learning Digest Mode",
        "source coverage and uncertainty checklist",
        "main figure design",
        "not inspected",
        "optional adapters as provenance helpers",
        "at least 10 core papers when enough verified and relevant papers exist",
        "validate_records.py",
        "build_ppt_outline.py --papers",
    ],
    "CHANGELOG.md": [
        "## 0.5.0 - 2026-06-03",
        "one-step research-to-PPT workflow guidance",
        "usage, workflow, and validation guides",
        "adapter-aware PPT outline generation",
    ],
    "RELEASE_CHECKLIST.md": [
        "v0.5.0 Release Checklist",
        "controlled workflow skill, not a live search engine",
        "optional provenance helpers",
        "examples/demo_outputs/",
        "v0.5.0 release notes present",
        "`VERSION` is `0.5.0`",
    ],
    "RELEASE_NOTES_v0.5.0_DRAFT.md": [
        "v0.5.0 Release Notes",
        "not a live search engine",
        "not a publication-ready literature review generator",
        "One-step research-to-PPT workflow guidance",
        "Adapter MVP",
        "No Semantic Scholar or OpenAlex adapters",
        "Human Verification Requirement",
    ],
    "FINAL_RELEASE_READINESS_v0.5.0.md": [
        "Current release `VERSION`: `0.5.0`",
        "Manual Release Commands For Later",
        "git diff -- examples/demo_outputs",
        "Do not run these until the final release is explicitly approved",
    ],
    "docs/README.md": [
        "Chinese README",
        "GitHub Quickstart",
        "One-Step Research-to-PPT",
        "Paper-Centric Learning Digest Mode",
        "Deep Learning Digest prompts",
        "Adapter Policy",
        "not a live search engine",
    ],
    "docs/GITHUB_QUICKSTART.md": [
        "Chinese README",
        "git clone",
        "Use With Codex",
        "Use With Claude Code",
        "One-Step Prompt",
        "Learning Digest Prompt",
        "Paper-Centric Deep Learning Digest Mode",
        "Human verification is required",
    ],
    "docs/USAGE_GUIDE.md": [
        "Version `v0.5.0` adds one-step research-to-PPT guidance",
        "not a live search engine",
        "not a publication-ready literature review generator",
        "arXiv-only records remain `preprint_only`",
        "one-step research-to-PPT workflow",
    ],
    "docs/ONE_STEP_RESEARCH_TO_PPT.md": [
        "Minimum User Input",
        "Copy-Paste Templates",
        "Minimal Prompt",
        "Recommended Prompt",
        "When To Ask Clarification",
        "Topic or research direction",
        "30-50 papers when feasible",
        "at least 10 when enough verified and relevant papers exist",
        "PPTX: not generated by default",
    ],
    "docs/PAPER_LEARNING_DIGEST_MODE.md": [
        "Paper-Centric Deep Learning Digest Mode",
        "Difference From Research Scout Mode",
        "Default Language Policy",
        "Stage 1: Scope Lock",
        "Stage 6: Strict QA And Repair Loop",
        "Selected paper",
        "Candidate table requirements",
        "Figure Policy",
        "source coverage",
        "figure pending",
    ],
    "docs/WORKFLOW_OVERVIEW.md": [
        "conservative evidence-first workflow",
        "One-Step Mode",
        "arXiv verifies preprint metadata only",
        "PPT outline is a presentation layer",
    ],
    "docs/VALIDATION_GUIDE.md": [
        "default reproducible validation path",
        "not prove publication-grade correctness",
        "Human verification",
    ],
    ".gitignore": [".cache/"],
    "references/live_source_adapter_policy.md": [
        "DBLP",
        "ACL Anthology",
        "OpenReview",
        "CVF",
        "arXiv",
        "Semantic Scholar",
        "OpenAlex",
    ],
    "references/provenance_schema.md": [
        "ProvenanceEntry",
        "PaperRecord",
        "preprint_only",
        "validate_records.py",
    ],
    "scripts/README.md": [
        "validate_records.py",
        "dependency-free",
        "provenance drift",
        "v0.5.0",
    ],
    "examples/adapter_assisted_literature_scout_prompt.md": [
        "Adapters can fail",
        "not publication-grade verification",
        "arXiv-only records",
    ],
    "examples/verified_rag_reliability_scout_prompt.md": [
        "Findings/demo/applied-track records",
        "Do not force every paper",
        "Markdown outline only",
    ],
    "examples/medical_image_classification_adapter_prompt.md": [
        "Lightweight Vision Transformers",
        "arXiv for preprint support only",
        "Do not treat arXiv-only papers as accepted",
    ],
    "examples/report_and_ppt_outline_prompt.md": [
        "Do not run a new literature search",
        "Validate schema/provenance first",
        "paper-by-paper details only as backup",
    ],
    "examples/no_adapter_offline_workflow_prompt.md": [
        "Do not call live adapters",
        "fully local",
        "cannot independently verify source claims",
    ],
    "examples/one_step_research_to_ppt_prompt.md": [
        "Generic Template",
        "Model KD Example",
        "RAG Reliability Example",
        "Medical Image Classification Example",
        "Do not treat arXiv-only papers as accepted",
    ],
    "examples/paper_learning_digest_prompt.md": [
        "Markdown-Only Paper-Centric Deep Learning Digest",
        "Generic Deep Learning Digest Prompt",
        "Model KD Deep Learning Example",
        "Medical Image Classification Example",
        "RAG Example",
        "Chinese-Output Example",
        "Markdown learning digest quality checklist",
    ],
    "templates/paper_method_card.md": [
        "Paper Method Card",
        "方法专家解读",
        "学生友好解释",
        "Methodology 拆解",
        "实验与证据简表",
        "主图与 Figure Design Analysis",
    ],
    "templates/main_figure_analysis_card.md": [
        "Main Figure Analysis Card",
        "Original caption",
        "figure pending",
        "Student Learning Takeaways",
        "Do not use placeholder boxes",
    ],
    "templates/paper_to_gap_matrix.md": [
        "Paper-To-Gap Matrix",
        "Natural-language gap links",
        "Minimum follow-up",
        "natural-language titles",
    ],
    "templates/method_taxonomy_table.md": [
        "Method Taxonomy Table",
        "Method family",
        "Selected papers",
        "Candidate papers",
        "Reusable design pattern",
    ],
    "templates/deep_learning_digest_report.md": [
        "Markdown-Only Paper-Centric Deep Learning Digest",
        "精选论文总览",
        "候选论文列表",
        "Source Coverage",
    ],
    "templates/candidate_paper_list.md": [
        "Candidate Paper List",
        "selected core",
        "PDF: not captured in this run",
        "Code: not checked deeply",
    ],
    "templates/markdown_learning_digest_quality_checklist.md": [
        "Markdown Learning Digest Quality Checklist",
        "No PPTX/PDF was generated",
        "Every selected paper",
        "No bare `PDF` token",
        "final-ready for personal learning",
    ],
    "templates/figure_source_table.md": [
        "Figure Source Table",
        "Original caption",
        "Not embedded reason",
    ],
    "templates/ideas_with_paper_links.md": [
        "Ideas With Paper Links",
        "Supporting papers",
        "Minimum experiment suggestion",
    ],
    "templates/source_coverage_checklist.md": [
        "Source Coverage Checklist",
        "Comprehensive within checked official/trusted sources",
        "Verification Checklist",
    ],
    "tests/record_validation_test_plan.md": [
        "dependency-free",
        "preprint_only",
        "strict",
    ],
    "tests/record_validation_smoke_test.md": [
        "validate_records.py",
        "publication-grade correctness",
        "human verification",
    ],
    "tests/report_generation_hardening/README.md": [
        "adapter-aware Markdown report generation",
        "not publication-grade correctness",
        "Source records are summarized",
    ],
    "tests/report_generation_hardening/report_generation_output.md": [
        "Source And Verification Summary",
        "preprint-only; not accepted without independent verification",
        "metadata/partial verification; acceptance remains cautious",
        "non-main paper type; do not treat as main-conference evidence",
        "do not prove publication-grade correctness",
    ],
    "tests/ppt_outline_hardening/README.md": [
        "Markdown only",
        "cluster/gap/idea-driven",
        "no PPTX is generated",
    ],
    "tests/ppt_outline_hardening/ppt_outline_output.md": [
        "Source strategy and evidence hygiene table",
        "Verification:",
        "Paper types:",
        "metadata/partial",
        "non-main findings",
        "preprint-only",
        "Backup Paper Card Suggestions",
        "Placeholder idea",
    ],
    "examples/demo_outputs/README.md": [
        "not publication-ready",
        "Medical image classification",
        "RAG reliability",
    ],
    "examples/demo_outputs/medical_image_classification_demo/README.md": [
        "controlled demo",
        "not a publication-ready literature review",
        "7 direct/low-label core papers",
        "No PPTX was generated",
    ],
    "examples/demo_outputs/rag_reliability_demo/README.md": [
        "controlled demo",
        "not a publication-ready literature review",
        "13 direct-core papers",
        "No PPTX was generated",
    ],
    "examples/demo_outputs/rag_reliability_demo/rag_reliability_demo_report.md": [
        "13, including 2 NeurIPS Datasets and Benchmarks benchmark/core anchors",
        "program-verified",
        "CRAG",
        "ClashEval",
    ],
    "examples/demo_outputs/medical_image_classification_demo/medical_image_classification_demo_report.md": [
        "7 direct or low-label core papers",
        "not publication-ready",
    ],
    "tests/adapter_live_smoke/adapter_live_smoke_report.md": [
        "sanity check",
        "not a publication-ready literature review",
        "preprint_only",
    ],
    "tests/adapter_workflow_integration/README.md": [
        "integration sanity check",
        "not publication-grade verification",
        "Fixture tests remain the default reproducible test path",
    ],
    "tests/adapter_workflow_integration/adapter_workflow_report.md": [
        "INT-ARXIV-ONLY",
        "preprint",
        "partially_verified",
    ],
}


def fail(message: str) -> None:
    print(f"FAIL: {message}")


def main() -> int:
    failures: list[str] = []

    for rel_path in REQUIRED_FILES:
        path = ROOT / rel_path
        if not path.is_file():
            failures.append(f"Missing required file: {rel_path}")

    for rel_path, snippets in REQUIRED_TEXT.items():
        path = ROOT / rel_path
        if not path.is_file():
            continue
        text = path.read_text(encoding="utf-8")
        for snippet in snippets:
            if snippet not in text:
                failures.append(f"Missing expected text in {rel_path}: {snippet}")

    if failures:
        for item in failures:
            fail(item)
        return 1

    print("PASS: quick repository validation completed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
