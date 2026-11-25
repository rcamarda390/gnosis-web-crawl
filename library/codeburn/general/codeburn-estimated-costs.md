---
title: "Estimated Costs (~)"
category: general
audience: agent
tags: ["codeburn"]
source_url: https://codeburn.app/docs/estimated-costs
last_reviewed: 2026-11-25
verified_against: "codeburn.app/docs snapshot 2026-10-12"
task: "Use Estimated Costs (~)."
relates_to:
---

# Estimated Costs (~)

> Source: https://codeburn.app/docs/estimated-costs · Verified against: codeburn.app/docs snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Estimated Costs (~).

When a dollar figure is partly an estimate, it says so.

## What the marker means

A dollar figure with a ~ in front, for example ~$2,655.00, includes calls priced from estimated tokens rather than from tokens or a cost the tool recorded. Tables that show it add the legend "~ estimated cost (priced from estimated tokens)".

Estimates come from tools that do not record everything. For example, some Cursor conversations keep only the visible text, so their tokens are estimated from it, and a model with no published rate yet can be priced at a stand-in rate.

## When it appears

The marker appears once the estimated part is at least 1% of the figure. A few unmetered calls inside a large measured total do not mark the whole total as a guess. A figure that reads $0.00 gets no marker.

The rule is the same in every view: CLI tables and JSON (isEstimated and estimatedCost on session rows), the desktop app including its headline totals, the macOS menu bar, the Windows tray, the GNOME extension and the VS Code status bar.

## Making Cursor exact

Sync or import Cursor's own usage export. It replaces the local estimates for the days it covers. See [Cursor Sync and Import](by-subject/codeburn/general/codeburn-cursor-sync.md). codeburn overview says how much Cursor spend is still priced from local files rather than from Cursor's bill.

## Other marks that look similar

| Mark | Where | Meaning |
| --- | --- | --- |
| ~ | Any dollar figure | Part of it is priced from estimated tokens, as above. |
| ~ | A pull request's spend | Approximate share. The transcript expired before per-turn capture, so the PR got an even share of the whole session. See [Pull requests](by-subject/codeburn/general/codeburn-sessions.md). |
| ≈ | Why did this session cost this | An estimate finding, such as a carried result or the starting context. See [Why did this session cost this](by-subject/codeburn/general/codeburn-sessions.md). |
