---
title: "CodeRabbit follow-up for PR 419: TypeScript snapshot follow-up: tested patch identity"
category: docs
audience: agent
tags: ["archify"]
source_url: https://github.com/tt-a1i/archify/blob/HEAD/docs/review-evidence/code-analysis-419-coderabbit.md
last_reviewed: 2026-11-25
verified_against: "archify@aff5c2b (2026-11-26)"
task: "Use CodeRabbit follow-up for PR 419: TypeScript snapshot follow-up: tested patch identity."
relates_to:
  - by-subject/archify/docs/archify-docs-review-evidence-code-analysis-419-coderabbit.md
  - by-subject/archify/docs/archify-docs-review-evidence-code-analysis-419-coderabbit-2.md
---

# CodeRabbit follow-up for PR 419

> Source: https://github.com/tt-a1i/archify/blob/HEAD/docs/review-evidence/code-analysis-419-coderabbit.md · Verified against: archify@aff5c2b (2026-11-26) · Last reviewed: 2026-11-25 · Task: Use CodeRabbit follow-up for PR 419: TypeScript snapshot follow-up: tested patch identity.

## TypeScript snapshot follow-up: tested patch identity

This follow-up addresses [captured TypeScript inputs](https://github.com/tt-a1i/archify/pull/419#discussion_r4048678649) and [validation revision attribution](https://github.com/tt-a1i/archify/pull/419#discussion_r4048678658).

Tested implementation: the uncommitted patch on 103e8153c3df9c865765e1da43a4d221731f8b46, with stable patch ID e3fe9d290a9688ba30ac0558c7575efcbde00bdd for archify/modules/code-analysis. Reproduce that identifier with git diff 103e815 -- archify/modules/code-analysis | git patch-id --stable. No runtime or test edits were made during this follow-up's full-suite run. Subsequent edits to this evidence file only annotate results.

The compiler uses a captured in-root file inventory (including negative lookups), source bytes and JSON metadata for configuration parsing and module resolution. Config inheritance, path aliases, package entry points and excluded-file classification remain supported. Installed config packages and uncommon config extensions are memoized and revalidated; a changed required input fails with extract/source-changed. The earlier OS-level filesystem-race limitation still applies.

Every result in this section applies to the patch ID above, not to bare 103e815:

## TypeScript snapshot follow-up: tested patch identity (cont. 1)

- Windows, Node 22.23.2, bundled Python selected with BAUIFY_PYTHON: node --test archify/modules/code-analysis/test/*.test.mjs — 94 passed, zero failed or skipped. Six new tests cover configuration/package mutations, removed and newly created resolution candidates, excluded declarations, installed config packages, uncommon config extensions, and UTF-16 configuration.
- Windows, Node 22.23.2, ARCHIFY_CHROME set to installed Chrome: node --test archify/test/code-analysis-browser.test.mjs archify/test/start.test.mjs — three passed, zero failed or skipped. This is automated browser evidence, not a new perceptual review.
- scripts/build-zip.sh under Node 22.23.2 — 151 files; a second build matched exactly. Tested archive SHA-256: 16bfdd3340da2875f917ea9bd62e28ae2c1583be5cf632ec772e23b4ea596818.
- node scripts/package-smoke.mjs <temporary-extraction>/archify — passed on Windows for that exact archive outside the repository.
- Full repository suite on the frozen patch: 1,691 tests, 1,615 passed, 9 failed, 67 skipped. Eight failures are the existing Windows Git \\.\nul fixture error in repository-evidence-replacement.test.mjs. The ninth was an empty precheck snapshot cannot start a second concurrent network request; an immediate isolated rerun with the same Node 22.23.2 runtime passed (one passed, zero failed or skipped). That result is inconclusive: without comparison against both revisions or a documented independent root cause, it does not establish whether the failure was related to the TypeScript snapshot patch. The full suite is not claimed green.

No GitHub review replies or thread-resolution actions were performed. No live Archify installation was changed.
