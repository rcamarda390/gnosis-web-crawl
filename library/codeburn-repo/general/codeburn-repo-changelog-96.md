---
title: "Changelog: 0.9.0 - 2026-04-24"
category: general
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md
last_reviewed: 2026-11-25
verified_against: "codeburn@29c1de8 (2026-11-23)"
task: "Use Changelog: 0.9.0 - 2026-04-24."
relates_to:
  - by-subject/codeburn-repo/general/codeburn-repo-changelog.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-95.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-97.md
---

# Changelog

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use Changelog: 0.9.0 - 2026-04-24.

## 0.9.0 - 2026-04-24

### Added (CLI)
- Claude Max 5x plan preset. codeburn plan claude-max-5x sets a $100/month budget for heavy Claude Code users.

### Fixed (CLI)
- Cursor provider failed on newer versions. Cursor 0.50+ stores session data in agentKv:blob:* entries instead of bubbleId:*. Added fallback parser that extracts usage from the new format.
- Cursor-agent provider missed Composer 2 sessions. Composer 2 stores transcripts in agent-transcripts/<UUID>/<UUID>.jsonl subdirectories instead of .txt files. Now scans both formats. Fixes #142.
- Codex showed wrong model names. Model info is now extracted from turn_context entries, showing exact names like "GPT-5.4" instead of generic "GPT-5".
- Codex edit detection showed 0 edit turns. Codex records file modifications as patch_apply_end events, not tool calls. Now tracks these events to enable one-shot rate and retry metrics.
- Compare chart bar colors didn't match legend. Non-winning model bars were grayed out despite the legend showing both colors. Bars now always display their assigned colors.

### Fixed (macOS menubar)
- Menubar icon invisible on macOS Tahoe (26.x). Status item failed to render on macOS 26.4+ due to window server registration timing. Fixed by starting as regular app, activating, then switching to accessory mode after setup. Fixes #146.
- High CPU usage (~14%). Removed duplicate refresh timer, increased LaunchAgent interval to 30s, added 5-second debounce on wake events.

## 0.8.9 - 2026-04-22

### Fixed
- Menubar showed stale prices. The "all providers" query used end: now while per-provider queries used end: endOfDay, causing sessions timestamped after the capture moment to be excluded from totals. Now uses periodInfo.range consistently across all queries.

### Changed (macOS menubar)
- Variable-width status item is now the default. The menubar pill hugs the rendered text in both compact and default modes instead of reserving a fixed 130pt slot.

## 0.8.8 - 2026-04-22

### Fixed (CLI)
- OOM crash on large session files. scanJsonlFile and parseSessionFile loaded entire files into memory via readViaStream (which defeated its own streaming by joining all lines back into one string). Switched both to the existing readSessionLines async generator that yields one line at a time. Contributed by @maucher (#132).

### Added (macOS menubar)
- Compact mode. Opt-in tighter menubar display: no decimals, variable width that hugs the text. Enable with defaults write CodeBurnMenubar CodeBurnMenubarCompact -bool true. Default off.

### Fixed (macOS menubar, shipped alongside via mac-v0.8.8)
- Plan tab never loaded on Claude Code 2.1.x. Keychain credential lookup filtered on kSecAttrAccount == "default", but Claude Code writes the macOS login username. Removed the hardcoded allowlist; the service name is sufficient to scope the query.
- Four keychain prompts on debug builds. Collapsed two-phase keychain enumeration into a single SecItemCopyMatching call.
- App Nap override not sticking. The beginActivity token was immediately overridden by AppKit. Now disables automaticTerminationSupport and suddenTermination at the process level.
