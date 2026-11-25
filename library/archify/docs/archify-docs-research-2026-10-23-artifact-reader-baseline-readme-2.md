---
title: "Standalone Explainer Reader Baseline: Measured results"
category: docs
audience: agent
tags: ["archify"]
source_url: https://github.com/tt-a1i/archify/blob/HEAD/docs/research/2026-10-23-artifact-reader-baseline/README.md
last_reviewed: 2026-11-25
verified_against: "archify@aff5c2b (2026-11-26)"
task: "Use Standalone Explainer Reader Baseline: Measured results."
relates_to:
  - by-subject/archify/docs/archify-docs-research-2026-10-23-artifact-reader-baseline-readme.md
---

# Standalone Explainer Reader Baseline

> Source: https://github.com/tt-a1i/archify/blob/HEAD/docs/research/2026-10-23-artifact-reader-baseline/README.md · Verified against: archify@aff5c2b (2026-11-26) · Last reviewed: 2026-11-25 · Task: Use Standalone Explainer Reader Baseline: Measured results.

## Measured results

lastControl in [measurements.json](https://github.com/tt-a1i/archify/blob/HEAD/docs/research/2026-10-23-artifact-reader-baseline/measurements.json) is the captured Chinese label (导出, 版本 3.2.1, 新版本 3.2.2). The table uses the same reading as [#1069](https://github.com/tt-a1i/archify/pull/1069).

| Revision | Viewport | State | scrollWidth / innerWidth | Overflow | Last top-level control | Fully visible |
| --- | --- | --- | --- | --- | --- | --- |
| dev b71d1b3 | 1440x900 | initial | 1440 / 1440 | No | Export, right edge 1360 | Yes |
| dev b71d1b3 | 390x844 | initial | 390 / 390 | No | Export, right edge 352 | Yes |
| #1066 bd524438 | 1440x900 | initial | 1440 / 1440 | No | Version 3.2.1, right edge 1360 | Yes |
| #1066 bd524438 | 1440x900 | update available | 1440 / 1440 | No | New version 3.2.2, right edge 1360 | Yes |
| #1066 bd524438 | 390x844 | initial | 438 / 390 | Yes | Version 3.2.1, right edge 438 | No |
| #1066 bd524438 | 390x844 | update available | 451 / 390 | Yes | New version 3.2.2, right edge 451 | No |

## Screenshots reviewed

| State | Screenshot |
| --- | --- |
| dev narrow initial: contained, no Version control | [dev-b71d1b3-390x844-initial.png](https://github.com/tt-a1i/archify/blob/HEAD/docs/research/2026-10-23-artifact-reader-baseline/screenshots/dev-b71d1b3-390x844-initial.png) |
| #1066 narrow initial: Version control clipped | [bd524438-390x844-initial.png](https://github.com/tt-a1i/archify/blob/HEAD/docs/research/2026-10-23-artifact-reader-baseline/screenshots/bd524438-390x844-initial.png) |
| #1066 narrow update available: wider clipped control | [bd524438-390x844-update-available.png](https://github.com/tt-a1i/archify/blob/HEAD/docs/research/2026-10-23-artifact-reader-baseline/screenshots/bd524438-390x844-update-available.png) |

The three 1440x900 screenshots from #1069 showed no overflow. Their numbers stay in the table; the image files are not checked in.

## Recorded result and scope

For this historical Chinese/390x844 comparison, recorded dev was contained while the recorded #1066 revision overflowed:

- recorded dev ends with the Export control at 352px and remains contained at 390px;
- the #1066 head appends Version at 438px initially and New version at 451px after an explicit check.

This result preserves the exact revision and fixture evidence above. It does not establish that P0 must depend on #1066, or that current dev cannot have an independent narrow-screen fix.

Later, [BlueboxC's contributor-run exact-upstream matrix on #1068](https://github.com/tt-a1i/archify/issues/1068#issuecomment-6371368371) covers English and Chinese, four styles, and 320/390/1440 viewports on exact upstream dev and the current #1066 head. BlueboxC's [single-reader.css before/after follow-up](https://github.com/tt-a1i/archify/issues/1068#issuecomment-6371823416) reports the same matrix before and after their candidate, while keeping stable-version fixtures distinct from untouched artifacts. Those records support the current P0 scope; this record neither reruns them nor adopts their candidate.

This remains a narrow evidence record, not a P0 implementation or approval to change the rendering path. P1 (identity presentation) and P2 (possible lighter disclosure) remain deferred.

## Limits

- This is one representative Chinese Explainer input, not a claim about every authored title, locale, style or diagram size.
- The explicit update result uses a deterministic local browser response solely to exercise the existing UI after reader action; it is not a network test, publication test or replacement for #1066's own offline/update coverage.
- These screenshots demonstrate geometry and visible control containment. They do not establish screen-reader behavior, contrast ratios, OS-level print output, or broad accessibility conformance.
- No runtime or UI code was changed for this record.
