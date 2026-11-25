---
title: "C7 implementation contract: Local viewer requests and snapshot rendering"
category: docs
audience: agent
tags: ["archify"]
source_url: https://github.com/tt-a1i/archify/blob/HEAD/docs/designDoc/code-analysis-c7-contract.md
last_reviewed: 2026-11-25
verified_against: "archify@aff5c2b (2026-11-26)"
task: "Use C7 implementation contract: Local viewer requests and snapshot rendering."
relates_to:
  - by-subject/archify/docs/archify-docs-designdoc-code-analysis-c7-contract.md
  - by-subject/archify/docs/archify-docs-designdoc-code-analysis-c7-contract-4.md
---

# C7 implementation contract

> Source: https://github.com/tt-a1i/archify/blob/HEAD/docs/designDoc/code-analysis-c7-contract.md · Verified against: archify@aff5c2b (2026-11-26) · Last reviewed: 2026-11-25 · Task: Use C7 implementation contract: Local viewer requests and snapshot rendering.

## Local viewer requests and snapshot rendering

All live POST requests require the local origin and X-Analysis-Token; paths are fixed by the service. POST /review accepts {action, id, reason?, expected?}. Acceptance requires a reason and the page's reviewTargetDigest (projected as reviewTarget); matching only the stable id is insufficient. Revocation does not require current source evidence and remains available for accepted-changed entries.

A review first prepares the new view, then saves the baseline and updates the HTML cache. view-context.json captures the original IR, mapping and presentation scope. The existing page builder reconstructs overview, component indicators, Atlas and captured tasks from that context plus the original facts/graph/findings, without extraction or report import. Successful review returns {saved:true, review, html, refreshRequired:false, artifactsSaved}. If artifact publication fails after the baseline was saved, the response remains explicit about saved:true, includes warnings and retains usable authoritative HTML in memory. Review does not rotate analysis.previous.

POST /analyze returns HTML, reuses the cache normally and starts a new analysis only for an initial request or explicit X-Analysis-Refresh: 1. A failed refresh preserves the last successful files and cache. POST /task accepts {ids, expected?} and returns {task, markdown} with current source verification; task validity and report binding remain separate from HTTP success. Live pages send expected: {[id]: reviewTarget} so a changed claim on the same AST snapshot is rejected with HTTP 409 and task/finding-changed. CLI and legacy ids-only task clients retain their existing task contract.

## Validation boundary

[Real-project validation](by-subject/archify/docs/archify-docs-validation-code-analysis-c7-real-repos.md) separates actual tool reports, illustrative fixtures, prototype checks, real viewer evidence and test runs before/after follow-up fixes. Reused passing results are not relabeled as final-commit runs. Native Windows execution, live GitHub collection, mixed-list browser acceptance and final release/CI checks require their own evidence.
