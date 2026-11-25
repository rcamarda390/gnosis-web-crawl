---
title: "CodeRabbit follow-up for PR 419"
category: docs
audience: agent
tags: ["archify"]
source_url: https://github.com/tt-a1i/archify/blob/HEAD/docs/review-evidence/code-analysis-419-coderabbit.md
last_reviewed: 2026-11-25
verified_against: "archify@aff5c2b (2026-11-26)"
task: "Use CodeRabbit follow-up for PR 419."
relates_to:
  - by-subject/archify/docs/archify-docs-review-evidence-code-analysis-419-coderabbit-2.md
---

# CodeRabbit follow-up for PR 419

> Source: https://github.com/tt-a1i/archify/blob/HEAD/docs/review-evidence/code-analysis-419-coderabbit.md · Verified against: archify@aff5c2b (2026-11-26) · Last reviewed: 2026-11-25 · Task: Use CodeRabbit follow-up for PR 419.

Reviewed PR head: 3bcad34bd55ac3758f15b7b961ee976d985c1ee8.
Target base: fdc5b183f743cbce1b6dacd07c43ecc224b05b78.
The first follow-up implementation was committed as 103e8153c3df9c865765e1da43a4d221731f8b46. Historical results below identify either that implementation or an explicitly unversioned working tree; none is a claim about later revisions.

## Disposition

- [Python source encoding](https://github.com/tt-a1i/archify/pull/419#discussion_r4043380955): fixed. Detect the declared Python encoding from captured bytes once, then reuse the decoded text for parsing and source display. Invalid encodings remain per-file parse diagnostics.
- [Concurrent dependency installation](https://github.com/tt-a1i/archify/pull/419#discussion_r4044781943): fixed. Atomic directory locking coordinates separate processes sharing the canonical module directory. Recheck the manifests under the lock; release on failure. Waits are bounded and stale locks require explicit recovery rather than risking a second installer.
- [JSON stage contract](https://github.com/tt-a1i/archify/pull/419#discussion_r4044781957) and [diagnostic fields](https://github.com/tt-a1i/archify/pull/419#discussion_r4044781965): fixed in the guide, including its later description of the pipeline.
- [Recursive SCC traversal](https://github.com/tt-a1i/archify/pull/419#discussion_r4044781969): fixed. Both rules use a shared iterative Tarjan implementation. Module-cycle and file self-cycle behavior remain distinct. A 16,000-node chain regression exercises both public rule entry points.
- [Shadowed Python loaders](https://github.com/tt-a1i/archify/pull/419#discussion_r4044781976): fixed for lexical bindings. Eager statements respect binding order; deferred bodies use conservative enclosing bindings. Parameters, local assignments, global/nonlocal writes, aliases, classes, and comprehension bindings are accounted for. Arbitrary runtime monkey-patching remains outside static extraction's guarantees.
- [Relative imports beyond a package](https://github.com/tt-a1i/archify/pull/419#discussion_r4044781987): fixed. Reject imports above package depth, including src layouts; retain relative imports when the analyzed root is itself a package. Corrected the hand-verified fixture, without changing the cycle policy.

## Disposition (cont. 1)

- Nested glob alternatives: fixed. Brace alternatives share wildcard translation with the surrounding expression, including nested braces and escaped literals. Unclosed braces retain the existing diagnostic.
- Standalone interactive test: fixed. The IR-change regression uses the same checkout-availability guard as the other integration test.

The older scratch-workspace and AI Voice output comments are already addressed in the reviewed head: neither set of paths remains tracked. Previously addressed launcher, dependency-manifest, workflow, NOTICE, and independent test-setup changes remain intact.
