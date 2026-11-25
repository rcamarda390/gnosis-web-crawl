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
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-89.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-91.md
---

# Changelog

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use Changelog: Added (CLI).

## Added (CLI)

- Cline provider support. CodeBurn now reads Cline task usage from both
  VS Code globalStorage (saoudrizwan.claude-dev) and Cline's
  ~/.cline/data task root. It reuses the existing Cline-family parser for
  ui_messages.json usage entries, deduplicates migrated tasks by the newest
  ui_messages.json, and exposes Cline in CLI provider filters, docs, and the
  macOS menubar provider tabs. Closes #130.
- Multiple Claude config directories. Set CLAUDE_CONFIG_DIRS to an
  OS-delimited list of paths (:-separated on POSIX, ;-separated on
  Windows) to scan more than one Claude data directory in a single run.
  Sessions across every configured directory roll up into one project row
  per project, so a user with ~/.claude-work and ~/.claude-personal
  who works on the same repo from both accounts sees one combined row
  rather than two split rows. ~ is expanded; missing or unreadable
  directories in the list are skipped instead of aborting the scan; if
  every listed entry is unreadable a one-line hint is written to stderr
  so a misplaced delimiter does not silently produce zero rows.
  Precedence: CLAUDE_CONFIG_DIRS > CLAUDE_CONFIG_DIR > ~/.claude.
  As part of this change ~ and ~/foo are now also expanded in
  CLAUDE_CONFIG_DIR (previously the value was passed through verbatim,
  which only worked when the shell expanded ~ before exporting).
  Closes #208.
- codeburn models command. Per-model breakdown across all providers,
  one row per (provider, model), sorted by cost. Each row carries Input,
  Output, Cache Write, Cache Read, Total, and Cost columns plus a Top Task
  cell showing the dominant task category and its cost share (e.g.
  Coding (42%)). Pass --by-task to explode each model into one row per
  task type, with provider/model cells blanked on subsequent rows of the
  same group and a horizontal divider between groups. Filters: --period
  (default 30days), --from/--to, --provider, --task, --top,

## Added (CLI) (cont. 1)

  --min-cost, --no-totals. Output formats: table (Unicode box-drawn,
  default), markdown (GitHub-flavored, copy-paste friendly), json,
  csv. The table renderer auto-sizes every column to its content and
  drops cache columns first, then input/output, then top-task when the
  terminal is too narrow to fit the full set. Headers are cyan, totals row
  is yellow, provider name is dim. Inspired by tokscale's per-model table
  and ccusage's responsive cli-table3 layout, ported to plain Node with
  no new runtime dependency.
- Per-day one-shot data in --format json. Each entry of daily[] now
  carries turns, editTurns, oneShotTurns, and oneShotRate (0-100,
  one decimal, null when no edit turns). Counts match the existing
  period-level activities[] rollup so a consumer can sum across days and
  reconcile. Closes #279.
