---
title: "C7 external diagnostics: real-project validation: Persistent local tryout with real diagnostics (cont. 2)"
category: docs
audience: agent
tags: ["archify"]
source_url: https://github.com/tt-a1i/archify/blob/HEAD/docs/validation/code-analysis-c7-real-repos.md
last_reviewed: 2026-11-25
verified_against: "archify@aff5c2b (2026-11-26)"
task: "Use C7 external diagnostics: real-project validation: Persistent local tryout with real diagnostics (cont. 2)."
relates_to:
  - by-subject/archify/docs/archify-docs-validation-code-analysis-c7-real-repos.md
  - by-subject/archify/docs/archify-docs-validation-code-analysis-c7-real-repos-3.md
  - by-subject/archify/docs/archify-docs-validation-code-analysis-c7-real-repos-5.md
---

# C7 external diagnostics: real-project validation

> Source: https://github.com/tt-a1i/archify/blob/HEAD/docs/validation/code-analysis-c7-real-repos.md · Verified against: archify@aff5c2b (2026-11-26) · Last reviewed: 2026-11-25 · Task: Use C7 external diagnostics: real-project validation: Persistent local tryout with real diagnostics (cont. 2).

## Persistent local tryout with real diagnostics (cont. 2)

The later read-only tryout-ruff-0171/permissions-validation.json audit also confirmed every copied tracked file's permission mode and type against upstream, every regular file's executable bit against the Git index, and 745 parent-directory modes. There were no differences. The index contains 1,508 regular non-executable files, 90 executable files and two symlinks; core.filemode is true. All 11 files with native EXE001 diagnostics are index 100644 and filesystem 0644 in both upstream and copy. Their diagnostics were not introduced by losing executable bits during copying. The current C7 source hashes bind bytes rather than Unix permission metadata; a chmod-only change is outside that freshness check.

A second persistent case at real-repos/tryout-ruff-canonical/ reuses the existing actual Ruff 0.14.13 empty native report and manifest. It shares the verified unchanged source copy, but has its own IR/configuration/output and reusable startup command in README.md / tryout.json. The complete 190-file generation manifest was checked against the copy before starting. Its public archify start and /analyze output preserve zero findings, the checked conventions/ruff rule, verified binding and complete source coverage. This provides actual empty-report data for main-thread UI acceptance without constructing an artificial clean result.

## Real-viewer evidence after v3 acceptance

The user accepted the illustrative v3 prototype before production controls were connected. Prototype counts, in-memory state changes, theme checks and narrow-viewport comparisons are design evidence only; they do not establish that a real baseline was saved or that a native tool produced the sample messages.

The historical real-page checks used the 77 native Ruff compatibility findings above with source mapping. Local records are under tryout-ruff-0171/browser-evidence/:

| Record | Directly established behavior |
|---|---|
| source-changed-rejected.jpg, rejected-review.json | A source edit after analysis is rejected by live acceptance; no baseline is created and the entered reason remains available. |
| accepted-persisted.jpg, accepted-review.json | Under source mapping, a Chinese reason is saved to the real baseline and the accepted error retains its configured/original severity. Captured facts and the previous-analysis timestamp are unchanged, confirming review did not start another analysis. This is not warning-default evidence. |
| revoked-after-evidence-change.json | An accepted item that needs re-review can still have its old baseline decision revoked. |
| final-clean-result.json | After restoring source and regenerating the actual Ruff report: 77 findings, verified content binding, comparable reimport and zero accepted entries. |
| empty-report.jpg | The separate canonical zero-diagnostic report is shown with its coverage rather than an invented positive result. |

## Real-viewer evidence after v3 acceptance (cont. 1)

The recorded view-live HTML for both Ruff cases embeds the same overlay.js/atlas.js bytes inspected in the subsequent read-only review. view-mixed also embeds those scripts and has HTTP/data evidence for 184 findings (107 internal, 77 external); its mixed-category filters have not been accepted through the browser. The JSON summaries and screenshots are local task evidence, not published CI artifacts. Later identity/task/source-label fixes need their own focused validation; these browser records are not reruns of that later version.
