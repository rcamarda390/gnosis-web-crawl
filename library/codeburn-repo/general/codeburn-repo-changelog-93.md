---
title: "Changelog: Fixed (macOS menubar)"
category: general
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md
last_reviewed: 2026-11-25
verified_against: "codeburn@29c1de8 (2026-11-23)"
task: "Use Changelog: Fixed (macOS menubar)."
relates_to:
  - by-subject/codeburn-repo/general/codeburn-repo-changelog.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-92.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-94.md
---

# Changelog

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use Changelog: Fixed (macOS menubar).

## Fixed (macOS menubar)

- Stuck loading spinner. The menubar ran --optimize on every 30-second background refresh. As sessions accumulated, optimize exceeded the 45-second timeout, and the loading overlay stayed forever with no fallback. Optimize is now stripped from all menubar fetches (use codeburn optimize in the CLI instead). On fetch failure with empty cache, the app retries without optimize so the spinner always clears.
- Stale data after overnight sleep. Cache keys used the period enum (.today) not a calendar date, so data from yesterday persisted after midnight. Cache now tracks the current date and clears itself on day rollover. Wake-from-sleep additionally clears all cached entries before fetching fresh data.
- Refresh button appeared to do nothing. Clicking refresh with stale cached data never showed the loading overlay because loading state only triggered on empty cache. Manual refresh and wake-from-sleep now explicitly request loading feedback.
- Update button stuck spinning forever. performUpdate() only reset isUpdating on failure. On success the installer kills and relaunches the app, but if the process survives (pkill fails silently), the button stayed on "Updating..." permanently. Now always resets on termination and clears the update badge on success.

## 0.9.6 - 2026-05-03

### Added (CLI)
- Goose provider. New provider for Block's Goose AI coding assistant.
- Antigravity provider. New provider for Antigravity IDE sessions.
- Antigravity model aliases. gemini-3-pro, flash-image, flash-lite, and community-contributed Gemini model IDs.
- GPT-5.5 display name for Codex.
- Deno support. deno dx added as a run method.

### Fixed (CLI)
- Streaming dedup. Claude Code streams each message.id multiple times (start, intermediate, stop). The old keep-first strategy lost tool_use blocks and understated output tokens by ~6.3%. Now keeps last occurrence content with first occurrence timestamp for correct date bucketing.
- $0.0000 display. Near-zero costs showed four decimal places instead of $0.00. Fixes #205.
- ANSI escape stripping. Shell commands containing ANSI color codes now cleaned across all providers.
- Antigravity dedup collision. Fixed key collision in session dedup. Added Codex ChatGPT Plus token estimation.
- Codex large session validation. Reads full first line for session meta validation; caps read size and handles torn writes.
- Codex fork dedup. Deduplicates forked Codex sessions to avoid double-counting.
- Windows dashboard hang. Fixed ExperimentalWarning and dashboard freeze on Windows.
- Hardcoded $ in forecast. Forecast comparison text now uses the configured currency symbol.

### Fixed (macOS menubar)
- Provider tabs showing $0.00 after idle. CLI timeout increased from 20s to 45s for cold file-cache latency. Loading overlay now appears when the all-provider payload confirms a provider has spend but its dedicated data hasn't loaded yet.
- Refresh button blocked by in-flight requests. Manual refresh now bypasses the in-flight guard so users can always re-fetch.
- Tab strip vs hero cost mismatch. Tab strip prefers the provider-specific payload cost when available, staying in sync with the hero section.
- Ghost status item on macOS Tahoe.
