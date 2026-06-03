# Final Release Readiness: v0.5.0

This document prepares a future `v0.5.0` public release. It does not publish, tag, or push anything by itself.

## Version Decision

Current local `VERSION`: `0.3.0-pre`.

Keep `VERSION` unchanged during this local packaging pass because no public release, tag, or GitHub release is being created yet. Update `VERSION` to `0.5.0` only during the explicit final release step after the release notes and validation results are reviewed.

## Final Validation Commands

Run from the repository root:

```bash
python quick_validate.py
python tests/run_adapter_fixture_tests.py
python tests/run_record_validation_tests.py
```

Run all helper script help commands:

```bash
python scripts/normalize_papers.py --help
python scripts/score_papers.py --help
python scripts/score_gaps.py --help
python scripts/deduplicate_ideas.py --help
python scripts/score_ideas.py --help
python scripts/build_ppt_outline.py --help
python scripts/export_markdown_report.py --help
python scripts/search_sources.py --help
python scripts/verify_papers.py --help
python scripts/enrich_papers.py --help
python scripts/validate_records.py --help
```

Run local smoke checks:

- v0.2-style script smoke chain.
- adapter-to-workflow integration artifact assertions.
- report generation hardening smoke test.
- PPT outline hardening smoke test.
- documentation grep for overclaiming language.
- `git diff -- examples/demo_outputs`.

## Expected Pass Criteria

- All validation commands pass.
- Fixture tests remain the default reproducible validation path.
- Live smoke and integration smoke artifacts are described as sanity checks only.
- `examples/demo_outputs/` has no diff unless a demo revision was explicitly requested.
- No generated PPTX files exist.
- No `.cache/`, `__pycache__/`, temporary files, private keys, env files, API keys, or local secrets are staged.
- Documentation says the skill is a controlled workflow skill, not a live search engine.
- Documentation says outputs are not publication-ready literature reviews.
- Adapters are described as optional provenance helpers.
- arXiv-only records remain `preprint_only`.
- DBLP metadata-only records remain partial verification.
- Findings/demo/workshop/non-main records remain distinct.

## No-Secret / Cache / Temp Checklist

Before any final release commit or push, check:

```bash
git status --short
git diff -- examples/demo_outputs
git ls-files .cache
git ls-files | findstr /I "__pycache__ .env id_rsa id_ed25519 .pem .key .pfx .p12 .pptx"
```

On non-Windows shells, replace `findstr` with `grep -Ei`.

## Release Decision Checklist

- [ ] Decide to update `VERSION` from `0.3.0-pre` to `0.5.0`.
- [ ] Move `CHANGELOG.md` local unreleased notes into a `0.5.0` section.
- [ ] Review `RELEASE_NOTES_v0.5.0_DRAFT.md`.
- [ ] Run the full validation suite.
- [ ] Confirm no demo output drift.
- [ ] Confirm no caches, secrets, temp files, bytecode, or PPTX files are staged.
- [ ] Commit final release packaging changes.
- [ ] Create the `v0.5.0` annotated tag only after explicit approval.
- [ ] Push only after explicit approval.
- [ ] Create the GitHub release only after explicit approval.

## Manual Release Commands For Later

Do not run these until the final release is explicitly approved:

```bash
git status --short --branch
python quick_validate.py
python tests/run_adapter_fixture_tests.py
python tests/run_record_validation_tests.py
git diff -- examples/demo_outputs
git add VERSION CHANGELOG.md RELEASE_NOTES_v0.5.0_DRAFT.md FINAL_RELEASE_READINESS_v0.5.0.md
git commit -m "Prepare v0.5.0 release"
git tag -a v0.5.0 -m "cs-top-conference-research-scout v0.5.0"
git push origin master
git push origin refs/tags/v0.5.0
gh release create v0.5.0 --title "cs-top-conference-research-scout v0.5.0" --notes-file RELEASE_NOTES_v0.5.0_DRAFT.md
```

If the default branch is `main`, push `main` instead of `master`. Do not force-push a tag if it already exists.

## Rollback Notes If Release Is Delayed

- Leave `VERSION` at `0.3.0-pre` until final approval.
- Keep `RELEASE_NOTES_v0.5.0_DRAFT.md` as a draft.
- Do not move the existing `v0.3.0-pre` tag.
- Do not publish partial local commits unless the final release strategy changes.
- If live sources drift, update smoke notes with uncertainty rather than fabricating successful verification.

