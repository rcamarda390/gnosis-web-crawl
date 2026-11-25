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
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-91.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-93.md
---

# Changelog

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use Changelog: Added (CLI).

## Added (CLI)

- MCP tool coverage detector. New optimize finding flags MCP servers
  whose tool inventory is largely unused. Inventory is observed from the
  Claude deferred_tools_delta JSONL attachments (exact tool names per
  session) instead of guessed at five tools per server. Token-savings
  estimates are cache-aware: schema bytes pay full input price on the first
  cache-creation turn of a session, then carry at the cache-read discount
  on subsequent turns, capped per call so we never claim more overhead
  than the call's own cache buckets could contain. Threshold:
  >10 tools available, <20% coverage, observed in ≥2 sessions. Closes #2.
- Session cost outlier detector. New optimize finding flags sessions costing more than 2x their peer-session average within the same project. Ignores sub-$1 outliers to avoid noise. Requires at least 3 sessions per project for a baseline.
- Context bloat detector. New optimize finding flags sessions where
  effective input/cache tokens are large and disproportionate to output.
  Cache reads are discounted in the estimate to avoid overstating cheap cached
  context. The report highlights top sessions by imbalance, notes sharp
  growth from the previous project session (within a 7-day baseline window),
  and suggests starting fresh with only the current goal, relevant files,
  failing output, and constraints. Sessions flagged here are excluded from
  the cost-outlier finding so the same session is not listed twice.
- Worth-it score detector. New optimize finding flags expensive sessions
  with weak delivery signals: no edit turns, repeated retries, or edit work
  that never landed in one shot, when no git/gh delivery command is
  observed. Framed as a conservative review candidate, not proof of waste.
  Sessions flagged here take priority and are excluded from both the
  context-bloat and cost-outlier findings so the same session is not listed
  more than once.

## Added (CLI) (cont. 1)

- Per-model efficiency metrics. JSON report includes edit turns, one-shot rate, retries per edit, and cost per edit for each model.
- Custom date range export. codeburn export --from --to exports a single custom period.
- Live Claude quota bar. Menubar shows real-time quota usage inside the agent tab strip with OAuth refresh gate.

## Fixed (CLI)

- Invalid --format silently accepted. All commands now reject unknown format values with a clear error and exit 1 instead of silently falling back to the default.
- Invalid --period silently accepted. getDateRange() no longer falls back to "week" on unknown periods. All period-accepting commands reject invalid values.
- status help text. Description said "today + week + month" but only today and month were shown. Fixed to match actual output.
- Windows Claude project paths. Claude Code project rollups now prefer
  the canonical cwd stored in session JSONL files instead of reconstructing
  paths from lossy directory slugs, and group case/slash variants together.
  Closes #217.
- all period semantics unified between CLI and dashboard. The dashboard treated --period all as all-time (epoch start) while the CLI bounded it to the last 6 months. Both now consistently mean "Last 6 months". Period helpers (Period, PERIODS, PERIOD_LABELS, toPeriod, getDateRange) consolidated into cli-date.ts. Use --from / --to for unbounded historical ranges.
- Popover anchor, tab strip flicker, and stale-data refresh. Batch of UI regressions from the menubar hardening round.
- Validator hardenings. Batch of edge-case fixes from the multi-agent bug hunt.
- Command injection in yield. yield now uses execFileSync instead of execSync to prevent shell injection via crafted branch names.
- SHA-256 checksum verification. Menubar installer verifies download integrity before replacing the running app.
