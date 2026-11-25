---
title: "codeburn-repo README: Telemetry"
category: general
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/README.md
last_reviewed: 2026-11-25
verified_against: "codeburn@29c1de8 (2026-11-23)"
task: "Use codeburn-repo README: Telemetry."
relates_to:
  - by-subject/codeburn-repo/general/codeburn-repo-readme.md
  - by-subject/codeburn-repo/general/codeburn-repo-readme-13.md
  - by-subject/codeburn-repo/general/codeburn-repo-readme-15.md
---

# codeburn-repo README

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/README.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use codeburn-repo README: Telemetry.

## Telemetry

<details>
<summary><strong>What the desktop app sends, and how to turn it off</strong></summary>

The CLI sends nothing. No wrapper, no proxy, no phoning home.

The desktop app, the macOS menu bar and the Windows tray can send an anonymous usage report.
Telemetry is on by default in every region. The Windows tray asks once, with Accept and Decline.
The desktop app and the macOS menu bar start with it on, and Settings turns it off at any time (on
desktop: Settings > Privacy & data > Anonymous telemetry). A choice you already made is kept.
Turning it off stops all sending, clears anything queued, and mints a fresh install id so past and
future reports cannot be linked. What is sent is listed below.

The only identifier is a random id generated on your machine. Events carry the calendar day, never
a clock time. Alongside each batch go the app version, platform, architecture and country.

usage_snapshot goes out at most once per calendar day. It is computed by the CLI so the app
and the tray report the identical shape, and every magnitude in it is a bucket, never an exact
figure. The daily report includes the names of the models, tools, skills and MCP servers you use,
alongside those bucketed counts.

## Telemetry (cont. 1)

| Field | What it carries |
|-------|-----------------|
| schema, period | Snapshot version, and the period label you were looking at (for example 30 Days) |
| providerCount, costBucket | How many providers had usage, and total spend as a range: <1, 1-10, 10-50, 50-200, 200-1k, 1k+ USD |
| models | Up to 8 model names, each with its cost bucket, turn-count bucket, one-shot rate, and up to 6 task categories with a turn bucket and share of that model's turns |
| categories | Up to 12 task category names (Coding, Debugging, Planning, …) with a turn bucket, one-shot rate, and up to 3 model names |
| providers | Up to 8 provider names with a cost bucket each |
| mcpServers, skills, tools | Up to 12 names each with a call-count bucket: 0, 1-10, 10-100, 100-1k, 1k+ |
| sessions | Session count bucket, and median session length as a bucket: <5, 5-15, 15-60, 60-240, 240+ minutes |
| efficiency | Cache hit rate and retry tax as shares of the total, to two decimals |

The other events are name-only:
