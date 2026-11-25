---
title: "Changelog: Added (cont. 2)"
category: general
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md
last_reviewed: 2026-11-25
verified_against: "codeburn@29c1de8 (2026-11-23)"
task: "Use Changelog: Added (cont. 2)."
relates_to:
  - by-subject/codeburn-repo/general/codeburn-repo-changelog.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-3.md
---

# Changelog

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use Changelog: Added (cont. 2).

## Added (cont. 2)

- The desktop session view has three screens. Inspect shows a prompt as request cards with an insights strip, Agents shows each subagent's lifecycle and cost, and Story tells a prompt in plain sentences.
- Claude usage is split by the account that was active. A machine that switches between a personal and a team organization stops reading as one blended total, and the macOS menu bar shows one row per account once two have been seen.
- Contracted-rate discounts, opt-in. A discounts section in the price config takes a percentage off list price by tool, model or token kind. It applies only to costs calculated from tokens, never to what a tool billed. Closes #1856.
- Sessions kept after their transcript was removed are marked. The sessions list, the export and the per-PR report say so.
- New Optimize finding idle-compaction-blocked for an autoCompactWindow that stops Claude Code's idle compaction from ever running. Closes #1799.
- The Windows tray forecasts when a quota window runs out and alerts before it does, like the menu bar.
- Optimize shows each fix's saving once and no longer archives slash commands you use.

## Changed

- Telemetry is on by default in every region, including the EU, EEA, UK and Switzerland, where it was off by default: the Windows tray asks once with Accept and Decline, and the desktop app and the macOS menu bar start with it on. Settings turns it off at any time, a choice already made is kept, and the [README lists what is sent](by-subject/codeburn-repo/general/codeburn-repo-readme.md).
- CodeBurn needs Node.js 22.15 or newer. Older Node has no Zstandard support, which Codex history now needs. On Node 22.14 or older the CLI exits with codeburn requires Node.js >= 22.15.0 and the current version, and the VS Code extension reports its runtime as too old.
- The JSON export has fixed keys. codeburn export --format json used the CSV column headers as JSON keys, so a program had to read API Calls and a Cost (USD) key that changed with the currency setting. The document is now codeburn.export.v3 with camelCase keys (apiCalls, cost, inputTokens, and so on) and the currency stated once at the top. The CSV files keep their headers. Scripts reading the v2 JSON need their key names renamed once.
- Dependencies and security: the zip crate (critical advisory) and Tauri 2.12 in the Windows tray, minimatch 11 and msal-node 7 in the VS Code extension, hono 4.13.13 (GHSA-5r4p-p66f-jhc7), @hono/node-server 2.1.6, zod 4, follow-redirects 1.16.2 in the desktop app, and vitest 5 (GHSA-qxg6-89mg-rqv8). Release signing jobs now wait for an approval in a release environment, and every CI action is pinned to a commit.
- The first refresh after the update takes longer, once. Settled days re-derive for the provider fixes below, and the Optimize, Compare and cache stores rebuild once.
- Compare and Optimize read history once per transcript. Each transcript keeps its own facts, so a period view stops re-reading everything, Compare scans self-corrections only inside the compared period, and the app no longer prefetches both pages.

## Changed (cont. 1)

- The punchcard request no longer runs the Optimize scan, and the desktop decodes CLI output as UTF-8 with a cap on the answer.
- The session view stays under the desktop's 16 MiB limit, and sessions --id --why opens a session with thousands of helpers without running out of memory.
- codeburn serve sheds memory when the heap is under pressure, not by resident size.
- The menu bar finds the desktop app's bundled CLI when none is on PATH.
