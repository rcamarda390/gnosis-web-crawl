---
title: "Changelog: Fixed (CLI)"
category: general
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md
last_reviewed: 2026-11-25
verified_against: "codeburn@29c1de8 (2026-11-23)"
task: "Use Changelog: Fixed (CLI)."
relates_to:
  - by-subject/codeburn-repo/general/codeburn-repo-changelog.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-86.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-88.md
---

# Changelog

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use Changelog: Fixed (CLI).

## Fixed (CLI)

- Codex 100% one-shot rate. Codex function_call arguments are JSON strings,
  not objects, and patch_apply_end stores file paths in changes object keys.
  Both are now parsed correctly.
- Claude toolSequence missing from session cache. apiCallToCachedCall was
  not forwarding the toolSequence field, so all cached Claude sessions lost
  their tool ordering data.
- Forge dedup key instability. The fallback deduplication key used the raw
  message array index, which shifts when messages are deleted between scans.
  Now uses a composite of model name and token counts. Also fixed a variable
  reference before its declaration that would crash at runtime when no tool
  call ID was present.
- Session cache rejected subagentTypes field. The cache validator did not
  recognize the subagentTypes array, causing entries with this field to be
  silently dropped and reparsed on every run.
- Conflicting date flags on status accepted silently. Passing --day
  with --from/--to, or --days with any other date flag, produced
  undefined behavior. Now exits with a clear error message.

## Changed (CLI)

- OpenCode provider uses shared SQLite parser. Delegates to
  sqlite-session-parser.ts (same module KiloCode uses), reducing the
  provider from 498 to 66 lines with no behavior change.

## Added (macOS menubar)

- Configurable menubar status period. The menubar dropdown now lets you
  choose which period (Today, 7 Days, Month, All Time) is shown in the status
  bar. Persisted via UserDefaults. Thanks @ozymandiashh. (#302)

## Fixed (macOS menubar)

- Loading watchdog killed healthy CLI fetches. The recovery loop ran every
  8 seconds with no backoff. Each attempt reset the generation counter,
  discarding in-flight CLI responses (45s timeout) before they could finish.
  Replaced with exponential backoff (8s to 60s, 6 attempts max) that skips
  recovery when a fetch is already in flight. Shows an error overlay with a
  Retry button after all attempts are exhausted.
- Multi-day cache key mismatch. selectedDay returned the earliest date
  instead of nil when multiple days were selected, and
  startInteractiveSelectionRefresh did not pass the day set to the cache key
  constructor. Both now match PayloadCacheKey normalization rules.
- Dead code cleanup. Removed RefreshBackoff.swift, its test file, and a
  broken test that called methods deleted in #393.

## Added (CLI)

- Agent and subagent tracking coverage across providers. Gemini sessions
  now emit one provider call per assistant message with token usage instead of
  one aggregate call per session, preserving per-message tools, bash commands,
  timestamps, and nearest user prompts. Existing cached aggregate Gemini
  entries are reparsed so the new per-message shape takes effect, and per-tool
  counts may increase because repeated tools are now attributed to the specific
  Gemini message that used them. Claude discovery also scans direct
  project-level subagents/*.jsonl files, and Codex agent tool normalization
  is covered by regression tests. Addresses #336. Thanks @ozymandiashh. (#340)
- Optimize tab with retry tax, routing waste, and token display modes. New
  codeburn optimize surface in the dashboard and menubar, with daily budget
  alerts and project drill-down. (#349)
