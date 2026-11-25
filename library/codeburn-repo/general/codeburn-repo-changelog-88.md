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
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-87.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-89.md
---

# Changelog

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use Changelog: Fixed (CLI).

## Fixed (CLI)

- OpenCode child sessions are attributed to their root session. The
  OpenCode parser now walks the unarchived session.parent_id subtree so
  child and grandchild agent sessions contribute token and tool usage under
  the discovered root session while still excluding child sessions from
  top-level discovery to avoid double counting. Thanks @ozymandiashh. (#343)
- OpenCode router sessions with missing usage are still reported.
  Some OpenCode router/provider combinations can persist assistant messages
  with text or tool activity but zero token and cost fields. The OpenCode
  parser now keeps those turns as zero-cost calls instead of dropping the
  session entirely. Closes #341. Thanks @ozymandiashh. (#342)
- OpenCode and Goose sessions on fresh installs. Both providers returned
  zero sessions on first run when their on-disk directories did not yet exist.
  Discovery now treats missing directories as empty instead of erroring out.
  (#347)
- One-shot rate detection for all non-Claude providers. Retry detection
  now sees multi-message flows correctly across providers, not only Claude.
  Follow-up to the v0.9.9 fix. (#355)
- Cursor #cursor-ws= compound-path separator in fingerprintFile.
  session-cache.ts only handled the OpenCode : separator, so Cursor's
  workspace-aware paths could fall back incorrectly. The fingerprint now
  strips both # and : compound suffixes. Thanks @renerichter. (#358)
- Per-provider multi-day data loss, division-by-zero, and decode
  fragility. Switching to Claude/Codex tab on 7-day/30-day/month periods
  previously only showed today's categories, models, sessions, and tokens
  because the cache shortcut only merged cost/calls. Per-provider periods now
  always do a full parse. Also floors maxCost at 0.01 to avoid NaN bar
  widths in ActivitySection and ModelsSection. (#362)
- Kiro post-February 2026 storage discovery. The Kiro provider now keeps
  legacy .chat support while also discovering extensionless session index

## Fixed (CLI) (cont. 1)

  files and nested execution files. Modern execution JSON is parsed for
  identifiers, timestamps, model IDs, conversation text, structured tools, and
  estimated token usage. Thanks @ozymandiashh. Closes #329. (#339)

## Fixed (macOS menubar)

- Per-provider refresh latency. Switching provider tabs took ~24s on heavy
  histories. Now ~2s via session cache safety and reuse. (#344)

## Added (CLI)

- IBM Bob provider. Discovers IBM Bob IDE task history, reuses the
  Cline-family parser for token/cost records, extracts model tags and
  workspace-based project names from session data. Closes #248.
