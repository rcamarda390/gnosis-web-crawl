---
title: "C7 implementation contract"
category: docs
audience: agent
tags: ["archify"]
source_url: https://github.com/tt-a1i/archify/blob/HEAD/docs/designDoc/code-analysis-c7-contract.md
last_reviewed: 2026-11-25
verified_against: "archify@aff5c2b (2026-11-26)"
task: "Use C7 implementation contract."
relates_to:
  - by-subject/archify/docs/archify-docs-designdoc-code-analysis-c7-contract-2.md
---

# C7 implementation contract

> Source: https://github.com/tt-a1i/archify/blob/HEAD/docs/designDoc/code-analysis-c7-contract.md · Verified against: archify@aff5c2b (2026-11-26) · Last reviewed: 2026-11-25 · Task: Use C7 implementation contract.

Base: labs/code-analysis at 10a608a743be58ede8069959cc6e502175677d7c. The user authorized implementation on 2026-11-11, accepted the v3 interaction prototype, then authorized the real viewer and follow-up fixes. The viewer is connected; the withdrawn v1 and the illustrative v3 prototype are design history, not evidence of native tool output. This independent change is being prepared as a draft PR; overlap with [Draft #1322](https://github.com/tt-a1i/archify/pull/1322) remains for maintainers to coordinate, without claiming replacement or importing its separate jscpd changes. Issue #1182 does not establish C7 scope approval.

## Delivered scope and implementation boundaries

The CLI and local viewer import existing ESLint JSON, Ruff JSON, SARIF 2.1.0 and GitHub review exports. Findings share Archify's evidence, task, baseline and comparison pipeline. The viewer adds source-aware browsing, coverage, evidence, task export and accept/revoke controls. Static reports retain captured data and tasks; they do not receive the local server's write/verification token.

| Responsibility | Reuse or adaptation | Archify-specific work |
|---|---|---|
| Lint detection | Existing ESLint/Ruff results | Native JSON adapters; no implementation or execution of their lint rules |
| SARIF validation | Pinned official OASIS schema; Ajv draft-04 and formats | Supported-subset normalization, local path/position handling, source binding and explicit partial/unsupported cases |
| Fallback source anchors | Adapted GitHub CodeQL Action line-hashing algorithm | Source/rule/component identity and repeated-occurrence handling; fingerprints are an identity aid, not proof that two claims are equivalent |
| Parser organization | reviewdog/DefectDojo as implementation references | Local adapters; their parser/runtime sources are not embedded |
| Evidence and review | Existing captured facts, hashing, task and baseline pipeline | External source contexts, supplemental text, claim digests, per-source comparability and safe acceptance checks |
| Viewer | Existing reader, component mapping, Classic/Atlas and page builder | Source filters/details, external evidence and review controls; no parallel browser implementation of overview/indicator derivation |
| GitHub collection | GitHub REST review-comment data | Explicit bounded GET-only collector and read-only import; no posting, automatic reviewer invocation or inferred thread resolution |

## Delivered scope and implementation boundaries (cont. 1)

Pins, adaptations and preserved terms are recorded in [vendor references](https://github.com/tt-a1i/archify/blob/HEAD/archify/modules/code-analysis/import/vendor/README.md). Interface inspiration is listed in the [v3 design](by-subject/archify/docs/archify-docs-designdoc-code-analysis-c7-interaction-v3.md). References do not imply runtime dependencies. This scope does not add report upload/configuration editing in the browser, an embedded lint runner, or an independent issue-management system.
