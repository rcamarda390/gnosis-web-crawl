---
title: "Changelog: 0.9.5 - 2026-05-01"
category: general
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md
last_reviewed: 2026-11-25
verified_against: "codeburn@29c1de8 (2026-11-23)"
task: "Use Changelog: 0.9.5 - 2026-05-01."
relates_to:
  - by-subject/codeburn-repo/general/codeburn-repo-changelog.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-93.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-95.md
---

# Changelog

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use Changelog: 0.9.5 - 2026-05-01.

## 0.9.5 - 2026-05-01

### Added (CLI)
- Homebrew. brew install codeburn (originally via tap, now in homebrew-core).
- GPT-5.3 and DeepSeek display names. GPT-5.3, DeepSeek Coder, DeepSeek Coder Max, DeepSeek R1.

### Fixed (macOS menubar)
- Menubar refresh loop. Was a single-fire Task that never repeated; now a proper while loop with 30s interval and force: true.
- Loading overlay flicker. Counter-based isLoading so concurrent fetches don't toggle the overlay.
- Rapid tab switching race. Previous fetch is cancelled when switching tabs; stale results are discarded via Task.isCancelled.
- Tab strip vs hero cost desync. Provider-specific and all-provider data now fetched in parallel so costs arrive from the same snapshot.
- Stale menubar icon after wake. forceRefresh now fetches today/all in parallel alongside the current selection.
- Accent color propagation. ThemeState is now @Observable; removes .id() view hierarchy teardown hack.
- Currency flash on first switch. Symbol and rate now apply atomically — no more wrong-symbol-with-old-rate flash.
- Export UI freeze. Uses terminationHandler instead of waitUntilExit; HHmmss in filename prevents overwrite on double-export.
- CurrencyState concurrency. Proper @MainActor isolation with Sendable conformance; nonisolated on pure static functions.
- Streak count. Iterates calendar days instead of sparse history entries so gaps correctly break streaks.
- TrendBar chart flicker. Stable date-based identity instead of UUID.

## Added (CLI)

- OpenClaw provider. Parses JSONL agent logs from ~/.openclaw/agents/ with legacy path support (.clawdbot, .moltbot, .moldbot). Token usage from assistant message usage blocks.
- Roo Code provider. Reads Cline-family ui_messages.json from VS Code globalStorage/rooveterinaryinc.roo-cline/tasks/.
- KiloCode provider. Reads Cline-family ui_messages.json from VS Code globalStorage/kilocode.kilo-code/tasks/.
- Qwen CLI provider. Parses JSONL sessions from ~/.qwen/projects/<project>/chats/.
- Droid provider. Parses sessions from ~/.factory/projects/.
- Durable daily cache. Cache hydration extracted into shared ensureCacheHydrated() called by all commands. Schema migration fills missing fields instead of nuking the cache. Old cache versions backed up before reset. Atomic file writes with fsync.
- Copilot auto-model buckets. Transcript inference uses auto-model naming for cleaner dashboard display.
- Cursor model aliases. Built-in aliases for Cursor proxy model names.

## Fixed (CLI)

- Gemini provider updated for JSONL format. Supports Gemini CLI 0.39+ which switched from JSON to JSONL.
- Duplicate hydrateCache() call in JSON reports. Removed redundant cache hydration inside runJsonReport().

## Changed (CLI)

- Daily cache version bumped to v4 with backward-compatible migration (v2+ supported).
- LiteLLM pricing snapshot replaces hardcoded pricing for Qwen and new models.
- 16 providers now supported (was 10).

## Added (macOS menubar)

- OpenClaw, Roo Code, KiloCode, Qwen, Droid tabs. Agent tab strip updated for all new providers.
- Instant cached data display. Shows cached data immediately instead of blocking on CLI refresh.

## Fixed (macOS menubar)

- Menubar stops updating after first load. Background refresh was silently skipped by the cache TTL guard. Data loaded once, then froze. Fixes #179.
- Menubar not dimming on inactive screens.
- Performance improvements. Reduced unnecessary redraws and CLI invocations.

## Added (macOS menubar)

- Right-click context menu. Right-click the status bar icon for "Check for Updates" and "Quit CodeBurn".
- Version label in footer.

## Changed

- README restructured with honeycomb provider hero image, 2x2 screenshot grid, and complete inline reference.
- bunx codeburn added as alternative install option.
