---
title: "C7 external diagnostics: real-project validation: Follow-up and remaining validation"
category: docs
audience: agent
tags: ["archify"]
source_url: https://github.com/tt-a1i/archify/blob/HEAD/docs/validation/code-analysis-c7-real-repos.md
last_reviewed: 2026-11-25
verified_against: "archify@aff5c2b (2026-11-26)"
task: "Use C7 external diagnostics: real-project validation: Follow-up and remaining validation."
relates_to:
  - by-subject/archify/docs/archify-docs-validation-code-analysis-c7-real-repos.md
  - by-subject/archify/docs/archify-docs-validation-code-analysis-c7-real-repos-5.md
  - by-subject/archify/docs/archify-docs-validation-code-analysis-c7-real-repos-7.md
---

# C7 external diagnostics: real-project validation

> Source: https://github.com/tt-a1i/archify/blob/HEAD/docs/validation/code-analysis-c7-real-repos.md · Verified against: archify@aff5c2b (2026-11-26) · Last reviewed: 2026-11-25 · Task: Use C7 external diagnostics: real-project validation: Follow-up and remaining validation.

## Follow-up and remaining validation

The draft-preparation review identified acceptance transfer between repeated SARIF results, extension results deduplicated together, related locations presented as primary, an old page receiving a changed external task claim, and indistinguishable same-tool source labels. These five defects received focused corrections and regressions. Explicit SARIF toolComponent.index: -1 was excluded as a defect after checking the specification body; schema acceptance alone was not treated as proof that the producer input was valid.

The SARIF follow-up ran node --test test/external-contract-regressions.test.mjs test/external-import.test.mjs test/external-task.test.mjs test/task.test.mjs test/external-review.test.mjs from the module directory: 63 passed, 0 skipped. Its three new regression groups first failed against the old implementation. Separately, the saved pre-fix SARIF review inputs were replayed through the current public extraction/evaluation/task helpers in a disposable repository: removing the accepted first occurrence left the second id stable and open despite unchanged source evidence; two extension components retained two ids; a logical-only primary retained related read context but no primary file, evidence digest or modification scope. An additional same-name/no-GUID component replay remained partial and required re-review after reordering. These are constructed contract probes, not native tool runs.

## Follow-up and remaining validation (cont. 1)

The task/source-label follow-up reproduced the old page's claim mismatch with real HTTP and Chrome interactions, then passed the existing root browser selection node --test test/code-analysis-task-browser.test.mjs with 4 passed, 0 skipped. The live page supplies the displayed claim digest, the service rejects changed claims with HTTP 409, HTTP rejection does not fall back to a captured offline task, and same-tool source options remain distinct by id. The task guard was also ablated: removing it made the stale-claim HTTP regression fail again; restoring it passed the focused check.

A later run of that browser selection passed 7/7, including an authored mixed fixture with one native finding and 41 ESLint findings. It covers source/category intersections and keyboard pagination, alongside the existing task/source and location-role cases. This is fixture browser evidence; the distinct 184-finding real mixed case remains HTTP/data-only.

These follow-up results establish the corrected boundaries at the tested working-tree state. Final candidate checks, package freshness and remote CI belong to the actual submitted revision; none is implied by the earlier green totals. The PR records that final revision's commands and results rather than backdating them into this evidence.
