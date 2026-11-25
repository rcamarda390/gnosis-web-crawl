---
title: "C7 external diagnostics: real-project validation: Warning-default follow-up"
category: docs
audience: agent
tags: ["archify"]
source_url: https://github.com/tt-a1i/archify/blob/HEAD/docs/validation/code-analysis-c7-real-repos.md
last_reviewed: 2026-11-25
verified_against: "archify@aff5c2b (2026-11-26)"
task: "Use C7 external diagnostics: real-project validation: Warning-default follow-up."
relates_to:
  - by-subject/archify/docs/archify-docs-validation-code-analysis-c7-real-repos.md
  - by-subject/archify/docs/archify-docs-validation-code-analysis-c7-real-repos-7.md
---

# C7 external diagnostics: real-project validation

> Source: https://github.com/tt-a1i/archify/blob/HEAD/docs/validation/code-analysis-c7-real-repos.md · Verified against: archify@aff5c2b (2026-11-26) · Last reviewed: 2026-11-25 · Task: Use C7 external diagnostics: real-project validation: Warning-default follow-up.

## Warning-default follow-up

The user approved the review-requested policy: cap imported lint errors at warning when severity is omitted, preserve info and originalSeverity, retain explicit source mode and keep AI review at warning. The default CLI threshold remains warning; an error-only gate can now pass when the only findings are default-capped external claims. Moving an earlier lint source from source mapping to the warning default requires baseline re-review and an incomparable comparison; --new-only refuses that policy transition.

The [real Ruff replay receipt](https://github.com/tt-a1i/archify/blob/HEAD/docs/assets/code-analysis-c7/review-20261112/ruff-warning-replay.json) records the 2026-11-12 import and Viewer replay. The local analysis.default-warning-20261112.config.json differs only by removal of external.severity; the original report, manifest and source were reused without running Ruff again. The view-default-warning-20261112 service and current screenshots show 77 warnings, zero errors, amber component indications and the original error level in import details.

All 77 records were checked individually: error became warning; originalSeverity remained error and binding remained verified; ids, source-only evidence digests and locations were unchanged; every review digest changed. The report SHA was unchanged while importSettingsDigest changed. This is newer-tool compatibility evidence rather than a failing canonical root CI scan, and the 77 tool claims were not independently confirmed as defects. It does not establish browser acceptance of the 184-finding mixed case.

Before synchronization with the newer target branch, the working tree based on bdd477bb7f76dedb7975bf9ecb1b86018b3ed44d plus the warning-default change passed the complete module suite (583/583, real jscpd, zero skips), the mixed browser selection (7/7) and npm run test:generated. These are pre-merge results, not validation of a later merged revision.

## Warning-default follow-up (cont. 1)

After incorporating target 91270ea0, local Node 22.23.5 checks passed: core CLI 19/19; the five Code Analysis Chrome suites 17/17 with no skips; generated-output checks; and the extracted-package smoke. The canonical ZIP was rebuilt twice with identical bytes. A constructed cold-package ESLint case confirmed the default warning gate (exit 1), error-only gate (exit 0) and evidence-valid task export (exit 0); this probe did not execute ESLint. Two added cross-contract regressions preserve known external differences when Go scope is unknown, and prevent verified report binding from upgrading an exhausted source-digest search. Isolated incorrect-merge ablations failed those regressions. Full module and final-head CI results are recorded in the PR rather than implied by earlier totals.

Environment for the original native runs: macOS, Node 20.20.2, Python 3.14.3. This evidence does not cover native Windows execution, a real nonempty canonical ESLint case, live GitHub review collection, full project behavioral tests, real 184-finding mixed-list browser acceptance, or exhaustive keyboard/accessibility and final-version visual acceptance. Those claims require their own scoped evidence rather than treating the earlier import and viewer checks as a substitute.
