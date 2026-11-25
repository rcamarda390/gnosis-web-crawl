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
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-88.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-90.md
---

# Changelog

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use Changelog: Fixed (CLI).

## Fixed (CLI)

- One-shot rate detection for non-Claude providers. Gemini and Mistral Vibe
  now emit per-assistant-message calls grouped by user turn, so retry detection
  sees multi-message Edit -> Bash -> Edit flows instead of counting each
  message as an independent one-shot turn. Kiro and Goose record per-message
  tool ordering via toolSequence for the same effect on aggregated sessions.
  Vibe prefers meta.json.stats.session_cost over price-derived estimates when
  available. Session cache bumped to v2. Closes #351.
- Reduced Claude parser OOM risk. Large Claude JSONL sessions retained
  full entry objects (text, thinking blocks, tool results) in memory during
  parsing, causing V8 heap exhaustion on heavy usage months. Entries are now
  compacted immediately after JSON.parse, keeping only the fields needed for
  cost/token aggregation. This is a mitigation - very heavy users may still
  need the streaming parser refactor planned next.
- Eager daily-cache hydration caused OOM on most CLI commands. Eight
  commands (report, today, month, export, optimize, compare, models, yield)
  called hydrateCache() which parses a 365-day backfill, even though only
  status --format menubar-json consumes the daily cache. Removed from all
  paths that parse their own date ranges via parseAllSessions.
- Session cache retained between status parses. The status --format json
  path parsed today and month ranges without clearing the in-process session
  cache between them, keeping both result sets pinned. Cache is now cleared
  after each period is consumed.
- Claude 1-hour cache write pricing. 1-hour cache writes are now priced
  at 2x base input (previously used the 5-minute 1.25x rate for all writes).
  Daily cache bumped to v6 so stale totals are recomputed. Closes #276.
- OpenCode MCP usage now counted. OpenCode stores MCP tool calls as
  <server>_<tool> names, which the shared MCP pipeline did not recognize.
  The provider now normalizes these to the canonical mcp__<server>__<tool>

## Fixed (CLI) (cont. 1)

  form so MCP breakdowns and optimize work correctly. Closes #308.
- Antigravity Windows language-server discovery. Antigravity detection now
  supports Windows process discovery, --extension_server_port,
  --extension_server_csrf_token, --flag=value syntax, and both wrapped and
  unwrapped Connect-RPC response shapes. Closes #249.
- Mangled project names in dashboard. The By Project and Top Sessions
  panels decoded slugs by splitting on -, which broke directory names
  containing dashes or dots (e.g. my-project rendered as my/project).
  Now uses the real project path instead. Closes #320.
- Cursor undated bubble rows misattributed to Today. Bubble rows without
  a createdAt timestamp were defaulting to the current date, inflating
  Today's spend. Now skipped at both the SQL and application level.
- Node version guard. Running on Node < 22.13.0 now prints a clear
  upgrade message instead of crashing with a cryptic node:sqlite parse
  error. Closes #319.

## Fixed (macOS menubar)

- All-provider refresh OOM. Refreshing with provider set to "All" could
  exhaust the V8 heap on accounts with heavy session history.
- Tab refresh recovery. Switching tabs during a refresh no longer leaves
  the panel in a stale loading state.
- Stale cache recovery. The menubar now detects and discards a corrupt or
  outdated on-disk cache instead of rendering zeroes until the next restart.
- Refresh timer hardening. The 30-second auto-refresh timer is now
  cancelled on sleep/wake and restarted cleanly, preventing overlapping
  refreshes after lid-open.
- Version display. The settings panel now shows the version without the
  v prefix for consistency with codeburn --version.
