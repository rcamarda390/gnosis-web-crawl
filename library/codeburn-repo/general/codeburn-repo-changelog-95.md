---
title: "Changelog: 0.9.3 - 2026-04-28"
category: general
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md
last_reviewed: 2026-11-25
verified_against: "codeburn@29c1de8 (2026-11-23)"
task: "Use Changelog: 0.9.3 - 2026-04-28."
relates_to:
  - by-subject/codeburn-repo/general/codeburn-repo-changelog.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-94.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-96.md
---

# Changelog

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use Changelog: 0.9.3 - 2026-04-28.

## 0.9.3 - 2026-04-28

### Added (CLI)
- Gemini CLI provider. Parses ~/.gemini/tmp/<project>/chats/session-*.json from Gemini CLI 0.38+. Uses real embedded token counts (input, output, cached, thoughts) with correct cached/fresh separation to avoid double-charging. Pricing for gemini-3.1-pro-preview, gemini-3-flash-preview, gemini-2.5-pro, gemini-2.5-flash. Tool normalization (ReadFile->Read, SearchText->Grep, Shell->Bash). Closes #166.
- Kiro provider. Parses .chat JSON session files with token estimation and auto-model naming (kiro-auto). Costed at Sonnet 4.5 rates via BUILTIN_ALIASES.
- Copilot VS Code workspace transcripts. Copilot now reads transcripts from VS Code's workspaceStorage/*/GitHub.copilot-chat/transcripts/ in addition to the legacy ~/.copilot/session-state/ path. Tokens estimated from content length, model inferred from tool call ID prefixes. Fixes #161.
- Auto-model naming. Cursor, Copilot, and Kiro store transparent model names (cursor-auto, copilot-auto, kiro-auto) instead of guessing the underlying model.

### Fixed (CLI)
- Cursor provider dropped all data older than 35 days. Hardcoded lookback silently excluded bubbles outside a 5-week window, making --period all return $0. Increased to 180 days. Fixes #159, fixes #163.
- Cursor-agent subagent transcript discovery. Scans subagents/ subdirectories.

### Added (macOS menubar)
- Gemini, Kiro, Copilot, OMP tabs. Agent tab strip now shows all detected providers. Cursor + Cursor Agent merged into a single Cursor tab.
- Accent color picker. 9 Apple-style system presets in the menubar header, persisted via UserDefaults.
- Tab costs match selected period. Provider tab costs now reflect the active period (Today/7 Days/30 Days/etc.) instead of always showing today.

### Changed
- Daily cache version bumped to v4 (forces recompute with auto-model naming).
- Cursor cache versioned to invalidate stale model names.
- Case-insensitive provider key matching for tab cost lookups.

## 0.9.2 - 2026-04-28

### Fixed
- Cursor provider reported $0 on newer Cursor versions. Cursor v3 stores zero token counts in bubbles. Now estimates tokens from text length when counts are zero. Fixes #159.
- Cursor provider dropped rows with NULL createdAt. The SQL filter silently excluded bubbles without a timestamp. Now includes them with a fallback timestamp. Fixes #163.
- AgentKv entries with plain string content were skipped. Not all agentKv content is a JSON array; plain strings are now counted toward usage.
- Subagent transcripts were not discovered. Transcripts inside subagents/ subdirectories are now picked up by the cursor-agent provider.

## 0.9.1 - 2026-04-25

### Added
- codeburn yield command. Correlates AI sessions with git history to categorize spend by outcome: productive (code shipped to main), reverted (commits later undone), or abandoned (work that never committed). Shows percentage breakdown so you know not just what you spent, but what happened to it. Accepts --today, --week, --month flags.
