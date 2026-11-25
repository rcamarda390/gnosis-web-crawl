---
title: "CodeRabbit review cost and latency controls: Repository evidence and trial"
category: docs
audience: agent
tags: ["archify"]
source_url: https://github.com/tt-a1i/archify/blob/HEAD/docs/research/coderabbit-review-cost.md
last_reviewed: 2026-11-25
verified_against: "archify@aff5c2b (2026-11-26)"
task: "Use CodeRabbit review cost and latency controls: Repository evidence and trial."
relates_to:
  - by-subject/archify/docs/archify-docs-research-coderabbit-review-cost.md
  - by-subject/archify/docs/archify-docs-research-coderabbit-review-cost-2.md
---

# CodeRabbit review cost and latency controls

> Source: https://github.com/tt-a1i/archify/blob/HEAD/docs/research/coderabbit-review-cost.md · Verified against: archify@aff5c2b (2026-11-26) · Last reviewed: 2026-11-25 · Task: Use CodeRabbit review cost and latency controls: Repository evidence and trial.

## Repository evidence and trial

The source assessment is pinned to 0c5550a6e5c7c3fc42ab6f2ed2c96d223461dbe3: [golden inventory](https://github.com/tt-a1i/archify/blob/0c5550a6e5c7c3fc42ab6f2ed2c96d223461dbe3/test/golden.mjs) contains 15 outputs with copies under examples/ and archify/examples/; [CI scope classification](https://github.com/tt-a1i/archify/blob/0c5550a6e5c7c3fc42ab6f2ed2c96d223461dbe3/scripts/ci-scope.mjs) independently selects generated checks for output-only changes. In [PR #800](https://github.com/tt-a1i/archify/pull/800), those 30 paths account for 5,550 of 9,221 changed lines across 69 files. That is potential input reduction for one PR, not a runtime estimate.

Observed on 2026-10-10: [PR #810](https://github.com/tt-a1i/archify/pull/810) pending 05:27:02 → completed 05:30:57 UTC (235 seconds); [PR #808](https://github.com/tt-a1i/archify/pull/808) final pending 02:16:54 → completed 02:29:33 UTC (759 seconds). These include queue and processing and are not a comparable before/after experiment.

A small trial can reuse normal PR work:

## Repository evidence and trial (cont. 1)

1. Record head/base SHA, effective configuration, full changed-file/line counts, excluded counts, reviewed commit range, trigger type and push count. Keep profile, checks, cache and summary settings fixed while testing the exact filters; separate first/full reviews from incremental ones.
2. Capture the CodeRabbit-specific pending → terminal transition for each head and attempt. Read the full [commit-status history](https://docs.github.com/en/rest/commits/statuses#list-commit-statuses-for-a-reference), using each record's created_at, rather than only combined status. If the current progress surface is a check run, retain its ID, timestamps, status and conclusion via [check runs](https://docs.github.com/en/rest/checks/runs). Missing timestamps are unavailable evidence. Do not change the reporting surface just to measure it.
3. Compare several similar scopes, avoiding pushes during a measured attempt; record superseded/error/rate-limited attempts separately. Report durations and sample sizes, not a promised percentage gain. Without internal telemetry, label the interval end-to-end wait.
4. Inspect reviewed/ignored paths and tool errors, and retain generated-check evidence at the final revision. Excluded, skipped or indeterminate files/checks are coverage gaps, never passes. Retain exact filters only if their source boundary remains correct; assess speed separately from freshness and visual acceptance.

Start with the narrow filters and batching existing review triggers. Profile changes, summary removal and disabled checks would mix coverage changes into the first latency trial and are not justified by these sources alone.
