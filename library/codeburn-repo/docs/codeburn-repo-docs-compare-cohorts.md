---
title: "Cohort model comparison (Compare → Cohorts)"
category: docs
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/docs/compare-cohorts.md
last_reviewed: 2026-11-25
verified_against: "codeburn@3ebcfb1 (2026-10-11)"
task: "Use Cohort model comparison (Compare → Cohorts)."
relates_to:
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-compare-cohorts-2.md
---

# Cohort model comparison (Compare → Cohorts)

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/docs/compare-cohorts.md · Verified against: codeburn@3ebcfb1 (2026-10-11) · Last reviewed: 2026-11-25 · Task: Use Cohort model comparison (Compare → Cohorts).

The classic Compare view answers "how do these two models differ across my whole
history?" by aggregating everything each model ever did. The Cohorts mode —
new in this change — answers a narrower question: how do the two models behave
on the same kind of work, over a population you can inspect?

## What an observation is (V1 definition)

* An observation is one edit turn (a turn that edited files) whose
  behavioral calls carry exactly one model. That model owns the
  observation. "Behavioral call" is CodeBurn's existing definition
  (src/behavioral-weight.ts): real requests, excluding supplementary
  accounting rows.
* The cost attributed to the model is the recorded cost of *that model's own
  calls inside the turn*. A session that used several models never transfers the
  cost of one model to another, and no session total is attributed to a
  "dominant" model.
  Supplementary accounting for that model remains part of its cost and token
  totals, without adding observations or changing behavioral ownership.
* Edit turns whose behavioral calls span two or more models are excluded
  from both cohorts, counted, and shown with their combined cost. This is the
  one place cohort counts diverge from compare --format json, which owns a
  turn by its *first* behavioral call (primaryTurnModel, src/compare-stats.ts)
  and so still counts a mixed turn for that first model. Cohort observations
  therefore equal a model's editTurns except for mixed turns it led.
* An edit turn with no behavioral model call at all is excluded the same way.
* A $0 cost on a model the pricing rules do not declare free (local models,
  subscription SKUs, explicit zero-rate overrides) is unknown cost, not zero:
  such observations keep their retry/one-shot weight (which needs no pricing)
  and are counted separately, but stay out of cost percentiles.

The classic mode's formulas are untouched; both modes remain available.

## What the mode shows

In order, before any metric:

1. Population — included observations per model, the distinct sessions they
   come from, excluded turns that mix models (with their combined cost),
   excluded turns without a behavioral model, and the unknown-cost count.
2. Inspect samples — the declared population itself, one row per
   observation (timestamp, project, session, category, cost, input / output /
   context-proxy tokens, retries). Every number on the page is reproducible
   from this list. Activating a row drills through to the owning session with
   the shared investigation navigation, keyed by the same provider/project/
   session triple the sessions report uses.
3. Cost per edit turn — median, P90, mean over cost-known observations, the
   one-shot rate and retry rate over the declared population (zero *observed*
   retries never proves code correctness), and a compact cost histogram whose
   top bucket is open-ended so outliers are never dropped.
4. Token volume — median/P90 of output, input, and the context proxy
   (input + cache-read tokens — a proxy, never presented as a measured context
   window).
