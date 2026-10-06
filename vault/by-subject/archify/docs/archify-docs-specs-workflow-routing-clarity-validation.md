---
title: "Workflow routing clarity: scope and validation"
category: docs
audience: agent
tags: ["archify"]
source_url: https://github.com/tt-a1i/archify/blob/HEAD/docs/specs/workflow-routing-clarity-validation.md
last_reviewed: 2026-10-06
verified_against: "archify@73aaa06 (2026-10-05)"
task: "Use Workflow routing clarity: scope and validation."
relates_to: ["archify-docs-specs-workflow-routing-clarity-validation-2"]
---

# Workflow routing clarity: scope and validation

> Source: https://github.com/tt-a1i/archify/blob/HEAD/docs/specs/workflow-routing-clarity-validation.md · Verified against: archify@73aaa06 (2026-10-05) · Last reviewed: 2026-10-06 · Task: Use Workflow routing clarity: scope and validation.

## Scope

Workflow v2 routes sharing a node must remain distinguishable: long shared
corridors, mixed-style/counterflow overlaps and colliding arrowheads are not
exempt merely because edges share an endpoint. Compatible terminal stubs of at
most 24 SVG units remain allowed. Fixed route coordinates remain authoritative;
automatic routes use separate ports and bounded local repair (one pass, at most
eight seed plans, offsets of ±16/±32).

Compiler and final-HTML checking share the classifier; readable v2 HTML is
checked from its actual path geometry rather than stale composition metadata.
Standard reports warnings, showcase reports failures. Workflow v1 and the
default geometry policy used by other diagram types remain unchanged. No new
schema fields, dependencies, layout engine or version changes are introduced.

## User-provided end-to-end comparisons

| Project | Before | After |
| --- | --- | --- |
| Maka | ![Maka before](../assets/workflow-routing-clarity/maka-before.png) | ![Maka after](../assets/workflow-routing-clarity/maka-after.png) |
| OpenPI | ![OpenPI before](../assets/workflow-routing-clarity/openpi-before.png) | ![OpenPI after](../assets/workflow-routing-clarity/openpi-after.png) |

These original screenshots are qualitative end-to-end examples, **not a
controlled same-input routing benchmark**. Labels, authored layout and topology
also changed. In particular, OpenPI before shows workflow-runtime internals,
whereas after shows the broader task-orchestration overview. The entire visual
difference must not be attributed to routing alone. Private project source and
local delivery artifacts are not included in this PR.

## Fixed-input acceptance evidence

The prior implementation acceptance used base commit `1c1e47ad` plus the
first-round changes as its second-round baseline. Same-input OpenPI comparison:
9 nodes and 13 edges retained; node geometry, 1210×776 canvas and authored
channelY=180 unchanged. Three long overlaps of 113/113/98 SVG units became zero;
proper crossings, ambiguous corridors, arrowhead collisions and label-clearance
issues were zero. Maximum bends decreased from 3 to 2; maximum stretch stayed
1.64. Public, sanitized regressions are checked in as
`archify/test/workflow-routing-clarity.test.mjs` and
`archify/test/workflow-shared-trunks.test.mjs`, with their matching fixtures.

Prior focused checks: 279 passed. Prior complete `env -u ARCHIFY_CHROME npm test`
from `archify/`: 2360 total, 2277 passed, 0 failed, 83 skipped (201.195 seconds).
Skipped tests are not browser passes. This evidence predates integration of
`upstream/dev` at `9a76b742`; final integration results are recorded in the PR.

Prior browser collection was run manually by the user: six frozen before/after
HTML files, light/dark themes at 1440×900 and 2048×1320, 24 screenshots inspected
by the agent. Browser receipts and independent perceptual review are distinct;
native visual-review fields were not rewritten as human approval. These are
reused results, not a new browser run for this PR or the newly authored Maka
screenshot above. Workflow runtime source SHA-256 at that acceptance:

| Source | SHA-256 |
| --- | --- |
| `archify/renderers/shared/geometry.mjs` | `dafdd8d3233a6e7a5ef3588a6f21a2651799af95f412afada201d6b68cdee68f` |
| `archify/renderers/workflow/workflow-compiler.mjs` | `4f494c35e5b9fbffd33a47e50adee14e0738c54f4900bc76bcacc8e8340ec266` |
| `archify/scripts/check-render-output.mjs` | `82ea7d9a826cbf2cf3c629a84b29d87b32a70a7fb439e87c2852e75164b13f15` |

## Fixed-input acceptance evidence (cont. 1)

Performance: Node 22.23.1, three warm-ups and ten measured runs per fixed input.
Median milliseconds (second-round baseline → candidate): OpenPI 31.890→38.163;
Maka 23.009→28.197; alternate Maka 22.295→28.440; fan-out 29.427→37.989;
bundled example 20.477→22.762; crowded fixture 9.585→13.691. Each met the agreed
ceiling of max(baseline × 1.25, baseline + 10 ms). Local raw project receipts
are intentionally not published; checked-in regressions are reproducible.
