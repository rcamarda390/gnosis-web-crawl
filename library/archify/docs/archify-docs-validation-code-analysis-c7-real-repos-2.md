---
title: "C7 external diagnostics: real-project validation: Completed real-data sequence"
category: docs
audience: agent
tags: ["archify"]
source_url: https://github.com/tt-a1i/archify/blob/HEAD/docs/validation/code-analysis-c7-real-repos.md
last_reviewed: 2026-11-25
verified_against: "archify@aff5c2b (2026-11-26)"
task: "Use C7 external diagnostics: real-project validation: Completed real-data sequence."
relates_to:
  - by-subject/archify/docs/archify-docs-validation-code-analysis-c7-real-repos.md
  - by-subject/archify/docs/archify-docs-validation-code-analysis-c7-real-repos-3.md
---

# C7 external diagnostics: real-project validation

> Source: https://github.com/tt-a1i/archify/blob/HEAD/docs/validation/code-analysis-c7-real-repos.md · Verified against: archify@aff5c2b (2026-11-26) · Last reviewed: 2026-11-25 · Task: Use C7 external diagnostics: real-project validation: Completed real-data sequence.

## Completed real-data sequence

For every row, the native report entered code-analysis check, the emitted findings.json passed its schema, and a second import of the same source was comparable with no new or disappeared finding. Valid empty reports still recorded the conventions source as checked.

For the positive Ruff 0.17.1 row:

1. Native Ruff emitted 77 diagnostics, and Archify imported 77.
2. A task for ISC004 in plugins/c-review/scripts/render_report.py retained the tool, original rule, positions, captured snippet and generation command. task --require-valid reported valid evidence.
3. A comment was appended only to the isolated source copy. The old task's cited line stayed available, but its whole-file/source-scope evidence changed; task --verify --require-valid exited 1 with changed evidence.
4. Ruff was explicitly rerun using the same configurations and scope, and the generation manifest was updated. Archify reimported 77 results with comparable: true and four findings marked evidence-changed.

The raw Ruff JSON bytes happened to remain identical after that comment-only edit. Its report SHA therefore did not change, while the generation-time source hashes and finding evidence did. This is why the report digest is provenance, not a sufficient freshness check.

The edit verifies source invalidation and report regeneration. It does not claim to fix an upstream issue, rerun an AI reviewer, or verify the project's runtime behavior. Both canonical configured scans were clean, so neither produced a nonempty canonical real-data task case; positive native task coverage comes from the explicitly labeled newer-Ruff compatibility run.

## Reproducible local evidence

The local evidence directory is denoted here as $C7_EVIDENCE_ROOT/real-repos/ and is kept outside this checkout. Its raw source, analysis files and screenshots are not submitted or publicly available through this document. It contains:

- results.json: ESLint and Ruff 0.17.1 observations and limitations.
- canonical-ruff-results.json: the separate Ruff 0.14.13 result.
- implementation.json: candidate base, implementation file hashes and clean original-source status recorded for these runs.
- commands/*.json: exact argv, cwd, exit code and captured stdout/stderr for generation, check, task, verification and reimport.
- *-report.json, *-manifest.json, *-analysis.config.json: actual native reports and their source/configuration evidence.
- *-analysis/, *-reimport/, ruff-after-refresh/, ruff-task.json, ruff-task-changed.json: generated analysis and task outputs.
- validate-real-repos.py: the isolated-copy report/check/task sequence. It expects its pinned ESLint runtime and Ruff scope inventory in that evidence directory. The canonical Ruff command and its distinct scope are recorded separately under commands/ruff-canonical-*.json.

The public entrypoints used after report generation were:

```sh
node bin/check.mjs REPO --language ts --config SOURCE_CONFIG --fail-on never --out ANALYSIS --json
node bin/check.mjs REPO --language ts --config SOURCE_CONFIG --fail-on never --compare ANALYSIS/findings.json --out REIMPORT --json
node bin/task.mjs ANALYSIS --finding FINDING_ID --root REPO --require-valid --format json --out TASK_JSON --json
node bin/task.mjs --verify TASK_JSON --root REPO --require-valid --format json --out VERIFIED_TASK_JSON --json
```

Use --language py for the Python cases. The source configuration limits AST extraction to the actual recorded lint file list and disables unrelated internal finding rules for this import acceptance run. That isolates C7 behavior without substituting a fake linter or changing upstream lint rules.
