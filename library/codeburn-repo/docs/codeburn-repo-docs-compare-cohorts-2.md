---
title: "Cohort model comparison (Compare → Cohorts): Selection and the volume band"
category: docs
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/docs/compare-cohorts.md
last_reviewed: 2026-11-25
verified_against: "codeburn@3ebcfb1 (2026-10-11)"
task: "Use Cohort model comparison (Compare → Cohorts): Selection and the volume band."
relates_to:
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-compare-cohorts.md
---

# Cohort model comparison (Compare → Cohorts)

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/docs/compare-cohorts.md · Verified against: codeburn@3ebcfb1 (2026-10-11) · Last reviewed: 2026-11-25 · Task: Use Cohort model comparison (Compare → Cohorts): Selection and the volume band.

## Selection and the volume band

The selection covers model A, model B, the interval (a custom date range when
one is active, otherwise the selected period), one project, and one activity
category. On the CLI the same selection exists as:

```bash
codeburn compare --format cohort-json                       # facets: models, projects, categories
codeburn compare --format cohort-json \
  --model-a <model> --model-b <model> \
  [--period 30days | --from 2026-08-01 --to 2026-08-31] \
  [--project <name|path>]... [--exclude <name|path>]... \
  [--category coding]
```

The desktop project picker uses the facet's canonical id and passes it as
--project-id=<id> (repeatable, cohort-json only). This selects exactly one
identity, so selecting /work/app cannot also include /work/app-backend.
The CLI's existing --project option continues to accept loose name patterns.

The volume band narrows the population to observations inside a token range
(output, input, or the context proxy). A band explicitly excludes — and counts —
observations that fall outside it and observations that carry no token
measure at all (missing data is never read as "small"). Rates are recomputed
over the remaining declared population.

## Fixed conventions

* Percentiles use linear interpolation at position (N-1)·p — for costs
  [1, 2, 4, 8] the median is 3 and P90 is 6.8. Pinned by tests on both the core
  (tests/compare-cohorts.test.ts) and the renderer mirror
  (app/renderer/lib/cohortStats.test.ts).
* No outlier removal, no sample equalizing, no automatic winner: the mode is a
  descriptive comparison of your own history. N and variation are always shown.

## Population-first contract

The cohort-json payload embeds the full observation list per model, so any
statistic is reproducible from the payload (and from the Inspect samples list)
without re-running anything. Volume-band math runs in the renderer over that
list (app/renderer/lib/cohortStats.ts, a mirror of the core math with the same
pinned convention) so band changes are instant.
