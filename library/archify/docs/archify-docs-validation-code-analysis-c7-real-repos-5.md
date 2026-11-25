---
title: "C7 external diagnostics: real-project validation: Automated contract and failure-path evidence"
category: docs
audience: agent
tags: ["archify"]
source_url: https://github.com/tt-a1i/archify/blob/HEAD/docs/validation/code-analysis-c7-real-repos.md
last_reviewed: 2026-11-25
verified_against: "archify@aff5c2b (2026-11-26)"
task: "Use C7 external diagnostics: real-project validation: Automated contract and failure-path evidence."
relates_to:
  - by-subject/archify/docs/archify-docs-validation-code-analysis-c7-real-repos.md
  - by-subject/archify/docs/archify-docs-validation-code-analysis-c7-real-repos-4.md
  - by-subject/archify/docs/archify-docs-validation-code-analysis-c7-real-repos-6.md
---

# C7 external diagnostics: real-project validation

> Source: https://github.com/tt-a1i/archify/blob/HEAD/docs/validation/code-analysis-c7-real-repos.md · Verified against: archify@aff5c2b (2026-11-26) · Last reviewed: 2026-11-25 · Task: Use C7 external diagnostics: real-project validation: Automated contract and failure-path evidence.

## Automated contract and failure-path evidence

The following are executed authored-fixture checks, separate from the actual tool runs above. The full 578-case run preceded the final UI semantic adjustments, the later identity/component/primary-location/task/source-label fixes and the warning-default switch:

| Selection | Executed result | Behavior covered |
|---|---|---|
| npm --prefix archify/modules/code-analysis test (repository root) | 578 tests; 562 passed, 16 skipped, 0 failed | Module-wide pre-follow-up evidence, including new external-map cases, captured view context, ordinary cached reload after review, UTF-8 reasons, stale review targets, artifact-write failure recovery, and existing task/comparison/overlay cases. All 16 skips require the real C6 ARCHIFY_TEST_JSCPD tool; no C7 case was skipped. |
| npm test (repository root) | 19 passed; 0 skipped | Public CLI/core smoke at that earlier working-tree state. |
| node --test test/external-map.test.mjs test/overlay.test.mjs test/atlas.test.mjs test/external-workflow.test.mjs test/external-serve-review.test.mjs (module directory) | 25 passed; 0 skipped | Later focused payload, map, Atlas, CLI and HTTP checks after the first UI semantic fixes. This selection does not execute browser filtering or keyboard interaction. |

The serve case confirms malformed and missing reports return structured errors while the saved successful HTML/findings and its tasks remain available. Restoring a report permits a fresh run, and a retired finding cannot be exported as current. A later test simplification removed redundant response-body cloning; the affected serve case was rerun successfully.

## Selected UI screenshots: warning default

The draft PR includes current screenshots from the 2026-11-12 warning-default replay on the real local service: [diagnostic counts on the directory map](https://github.com/tt-a1i/archify/blob/HEAD/docs/assets/code-analysis-c7/overview-map.jpg), [finding filters and list](https://github.com/tt-a1i/archify/blob/HEAD/docs/assets/code-analysis-c7/findings-list.jpg), and [the original rule with captured code evidence](https://github.com/tt-a1i/archify/blob/HEAD/docs/assets/code-analysis-c7/finding-evidence.jpg). The same pinned Trail of Bits source, Ruff 0.17.1 report and manifest now yield 77 warnings and zero errors, with original error severity and verified source binding preserved; Ruff was not rerun. Conditions are 1280×720, Light, Classic, Still, 100% zoom and a 420px reader. The main-thread Codex agent inspected these images; human approval is not claimed. The map groups real directories and does not assert inferred runtime dependencies.

The previous source-mode versions of these three images remain in Git history at bdd477bb7f76dedb7975bf9ecb1b86018b3ed44d; the historical local browser evidence also remains source-mode evidence. The current links above must not be used to illustrate the old 77-error presentation. Raw source snapshots and the rest of the local evidence remain outside this checkout.
