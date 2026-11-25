---
title: "CodeRabbit follow-up for PR 419: Filesystem-race finding: hardened, not fully closed"
category: docs
audience: agent
tags: ["archify"]
source_url: https://github.com/tt-a1i/archify/blob/HEAD/docs/review-evidence/code-analysis-419-coderabbit.md
last_reviewed: 2026-11-25
verified_against: "archify@aff5c2b (2026-11-26)"
task: "Use CodeRabbit follow-up for PR 419: Filesystem-race finding: hardened, not fully closed."
relates_to:
  - by-subject/archify/docs/archify-docs-review-evidence-code-analysis-419-coderabbit.md
  - by-subject/archify/docs/archify-docs-review-evidence-code-analysis-419-coderabbit-3.md
---

# CodeRabbit follow-up for PR 419

> Source: https://github.com/tt-a1i/archify/blob/HEAD/docs/review-evidence/code-analysis-419-coderabbit.md · Verified against: archify@aff5c2b (2026-11-26) · Last reviewed: 2026-11-25 · Task: Use CodeRabbit follow-up for PR 419: Filesystem-race finding: hardened, not fully closed.

## Filesystem-race finding: hardened, not fully closed

[Directory replacement race](https://github.com/tt-a1i/archify/pull/419#discussion_r4044781999): the finding is valid. The original walker trusted old directory entries, and the adapters subsequently reopened live paths.

The follow-up adopts the repository's package-stager pattern: record ancestor identities and metadata, reject symlinks and real-path escapes, open regular files with no-follow flags where supported, compare descriptor identity and path state before and after reading, and retain source bytes in memory. TypeScript's compiler host reads that snapshot; Python receives the captured bytes rather than reopening paths. Regressions reject directory replacement after enumeration and file replacement before opening, skip preexisting external links, and verify captured bytes survive later edits.

This is a practical mitigation, not an OS-atomic filesystem snapshot or a proof against every adversarial replacement sequence. In particular, portable Node APIs do not provide descriptor-relative no-follow traversal of every ancestor on all supported hosts. Fully closing that stronger security requirement needs a reviewed native/OS-specific traversal or trusted filesystem snapshot design and host-specific attack tests. Do not mark this review thread fully resolved based only on these checks.

## Historical validation and revision attribution

The PR description still describes an earlier, unversioned implementation working tree and names main as its comparison base. Those results (including Code Analysis, packaging, update-concurrency and Windows ESM failures) have no recoverable exact commit attribution. They are historical only, not results for 103e815 or the current patch. The actual target for the reviewed follow-up is dev at fdc5b183f743cbce1b6dacd07c43ecc224b05b78. This evidence supersedes the PR description for revision attribution without changing its recorded outcomes.

## Historical validation and revision attribution (cont. 1)

- Implementation committed as 103e815 (pre-commit run): node --test archify/modules/code-analysis/test/*.test.mjs: 88 passed, zero failed or skipped on Windows, using the bundled Python interpreter through BAUIFY_PYTHON.
- Implementation committed as 103e815 (pre-commit run): node --test archify/modules/code-analysis/test/review-regressions.test.mjs under Node 22.23.2: all 10 new regressions passed on the final source.
- Unversioned, changing working tree based on 3bcad34 before 103e815; not attributable to one commit: npm test from archify/ under Node 22.23.2: 1,691 tests, 1,616 passed, 8 failed, 67 skipped. All eight failures are in repository-evidence-replacement.test.mjs, at fixture git init --template=, with fatal: unable to access '\\.\nul': Invalid argument. They do not reach the code under review. The full suite is not claimed green. Its Code Analysis integration check passed; the final narrow Python changes were subsequently verified by the module and Node 22 regression runs above.
- Implementation committed as 103e815 (pre-commit run): Standalone checkout-availability check: setting BAUIFY_ARCHIFY_ROOT to an absent temporary path and running interactive.test.mjs produced one passing argument test and two intentional checkout-dependent skips.
- Archive committed in 103e815: Final scripts/build-zip.sh under Node 22.23.2: 149 files. A second build compared byte-for-byte equal with archify.zip.
- Archive committed in 103e815: node scripts/package-smoke.mjs <temporary-extraction>/archify: passed on Windows for the final ZIP, extracted outside the repository.
- Staged change subsequently committed as 103e815: git diff --check and git diff --cached --check: passed. No new visual layout is introduced by this follow-up; no fresh perceptual review is claimed.
