---
title: "Changelog: Added (CLI)"
category: general
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md
last_reviewed: 2026-11-25
verified_against: "codeburn@29c1de8 (2026-11-23)"
task: "Use Changelog: Added (CLI)."
relates_to:
  - by-subject/codeburn-repo/general/codeburn-repo-changelog.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-85.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-87.md
---

# Changelog

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use Changelog: Added (CLI).

## Added (CLI)

- Hermes Agent provider. Track token usage, cost, and tool breakdowns
  for Hermes Agent sessions. Reads from ~/.hermes/state.db and per-profile
  databases. Supports session-level accounting with actual/estimated costs
  from Hermes, falling back to CodeBurn's model pricing table. Supersedes
  #386, closes #368.

## Fixed (CLI)

- Per-file parse isolation. A single malformed session file no longer
  aborts the run or empties the daily-history trend; parse failures are cached
  so broken files are not re-read every run. (#441, #450, #453)
- Codex fork dedupe is content-addressed, fixing undercounting of
  divergent events. (#458)
- Model-name matching on the version boundary so e.g. claude-opus-4-6
  and claude-opus-4-8 no longer collapse to the same tier. (#417)
- Vercel AI Gateway data now flows through aggregation instead of reporting $0;
  Fable 5 and Mythos 5 price correctly ($10/$50). (#432, #466)
- Cache-read tokens are no longer double-counted in the models report. (#447)
- Critical-path fetches (pricing, currency) now time out so a stalled network
  cannot wedge the CLI or menubar. (#445, #448)
- Cursor lookback is period-aligned with a 6-month floor. (#432)
- Antigravity hook stale path repair. codeburn antigravity-hook install
  now installs the statusLine command through a persistent codeburn binary
  from PATH and repairs older CodeBurn-owned hooks that pointed at stale local
  build artifacts, preventing agy from auto-disabling capture after
  MODULE_NOT_FOUND failures.

## Added (macOS menubar)

- App icon. (#455)
- Configure CLAUDE_CONFIG_DIRS from Settings. (#434, #436)

## Fixed (macOS menubar)

- Refresh reliability. The app awaits the CLI's exit via its termination
  handler instead of blocking a queue thread, and caps concurrent CLI spawns —
  fixing the menubar wedging on "Loading…" after a long idle. (#462)
- Recover from stuck loading when an in-flight refresh is orphaned across
  sleep/wake. (#412)
- Use the correct currency enum in the Settings picker. (#435)

## Added (CLI)

- MCP project profile advisor. codeburn optimize now flags MCP servers
  that are useful in one project but loaded into other projects where they are
  never invoked, with a project-scoping prompt that preserves the hot workflow
  while reducing cold-project schema overhead. Thanks @ozymandiashh. (#356)
- MCP and skill reliability report. codeburn optimize now detects MCP
  servers and skills whose edit turns are disproportionately retry-heavy,
  using turn-level MCP/Skill call evidence and a shared-turn token estimate so
  one retry-heavy turn is not double-counted across multiple capabilities.
  Thanks @ozymandiashh. (#357)
- VSCodium storage discovery. Copilot, Roo Code, and KiloCode now scan
  VSCodium and VS Code Insiders storage roots in addition to VS Code, so
  usage from VSCodium is included automatically. Thanks @ozymandiashh. (#233)
- Tooling breakdowns in dashboard and menubar. New panels showing core
  tools, MCP servers, and shell command usage per session and across periods.
- File-aware retry detection with typed ToolCall. One-shot rate now tracks
  which file was edited, so editing file A then file B after a shell step no
  longer counts as a retry. Claude and Codex extract file paths from tool
  inputs; Codex also parses patch_apply_end changes and JSON-encoded
  function_call arguments. Providers without file path data fall back to
  tool-name-based detection.
