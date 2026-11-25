---
title: "Drill-through: from aggregates to the sessions behind them: Data path"
category: docs
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/docs/drill-through.md
last_reviewed: 2026-11-25
verified_against: "codeburn@3ebcfb1 (2026-10-11)"
task: "Use Drill-through: from aggregates to the sessions behind them: Data path."
relates_to:
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-drill-through.md
---

# Drill-through: from aggregates to the sessions behind them

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/docs/drill-through.md · Verified against: codeburn@3ebcfb1 (2026-10-11) · Last reviewed: 2026-11-25 · Task: Use Drill-through: from aggregates to the sessions behind them: Data path.

## Data path

The renderer stays a pure view over CLI JSON. The drill-through report is
codeburn sessions --format json --contributions — the same session rows and
the same --project/--exclude/--provider filtering semantics as the plain
report, plus per-session contributions.segments (call-day slices with
category, git branch, model costs and usage, and active PR set) and canonical identities
(projectId, provider, sessionId). Transcripts never cross the IPC
boundary; the report is fetched only while a selection is active, and every
chip combination is computed client-side over the full fetched population.
