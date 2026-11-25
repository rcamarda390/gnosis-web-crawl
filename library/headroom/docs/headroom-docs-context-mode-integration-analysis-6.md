---
title: "context-mode → Headroom: enterprise plugin & variant analysis: 8. Follow-up verification"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/context-mode-integration-analysis.md
last_reviewed: 2026-11-25
verified_against: "headroom@0d7d61d (2026-10-06)"
task: "Use context-mode → Headroom: enterprise plugin & variant analysis: 8. Follow-up verification."
relates_to:
  - by-subject/headroom/docs/headroom-docs-context-mode-integration-analysis.md
  - by-subject/headroom/docs/headroom-docs-context-mode-integration-analysis-5.md
  - by-subject/headroom/docs/headroom-docs-context-mode-integration-analysis-7.md
---

# context-mode → Headroom: enterprise plugin & variant analysis

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/context-mode-integration-analysis.md · Verified against: headroom@0d7d61d (2026-10-06) · Last reviewed: 2026-11-25 · Task: Use context-mode → Headroom: enterprise plugin & variant analysis: 8. Follow-up verification.

## 8. Follow-up verification

All four items flagged as open in the first pass are now resolved.

headroom-managed/ is the SaaS arm, and it is unlicensed.
headroom-managed/pyproject.toml: name = "headroom-managed", `description = "Headroom SaaS
Platform - Managed context window optimization", version = 0.1.0. It has app/auth.py`,
app/middleware/, app/routes/, app/services/, app/models.py, alembic migrations, and a
pilot/. There is no license field and no LICENSE file — i.e. proprietary by default.

This *sharpens* the §6 blocker rather than easing it. ELv2 forbids providing the software "to third
parties as a hosted or managed service." The product whose name is literally *Managed* is the one
place context-mode-derived code cannot go without an explicit commercial grant from the copyright
holder. Plan the plugin boundary so that headroom-managed consumes only Apache-2.0 core
interfaces, never ELv2 implementations.

headroom/audit/reads.py does not overlap P3 — and it independently validates the whole thesis.
It is a *measurement* tool, not an audit trail: it streams Claude Code *.jsonl transcripts to size
"the addressable bytes for each Read compression mechanism... so defaults are set from traffic, not
theory." No policy, no tamper-evidence. P3's audit trail remains a gap.

Two lines in its docstring are the most useful corroboration in either repo:

## 8. Follow-up verification (cont. 1)

- *"context residency — how many assistant turns each Read stays in context (the multiplier on its
  prefix-cache read cost; the case for compress-before-cache-entry)"* — Headroom is already
  arguing, from its own traffic, for moving earlier in the pipeline. context-mode is the terminus of
  that argument: compress before context entry, not merely before cache entry.
- *"identical repeat — a dedup mechanism for this was prototyped and removed: it measured 0.1% of
  Read bytes on real traffic."* — Headroom has already empirically established that
  message-history-level dedup is worthless. The addressable bytes are at the tool boundary, not in
  history. That is the same conclusion the realignment reached from the cache side, arrived at
  independently from the traffic side.

It *does* overlap P5 — audit/reads.py and context-mode's session/analytics.ts are two
independent implementations of counterfactual measurement over the same transcript corpus. Merge
them rather than porting; audit/reads.py has the better mechanism taxonomy, analytics.ts has
multi-host coverage and per-project attribution.

No plugin-authoring docs exist. docs/ is a Next.js site (app/, content/, components/);
wiki/ has nothing on extension authoring (only macos-deployment.md matched). plugins/headroom-oauth2/SPEC.md
remains the de-facto authoring reference — which means whichever plugin lands first sets the house
style. Worth writing the authoring doc as part of P1.
