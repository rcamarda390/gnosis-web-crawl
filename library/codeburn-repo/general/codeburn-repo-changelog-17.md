---
title: "Changelog: Added (macOS) (cont. 4)"
category: general
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md
last_reviewed: 2026-11-25
verified_against: "codeburn@29c1de8 (2026-11-23)"
task: "Use Changelog: Added (macOS) (cont. 4)."
relates_to:
  - by-subject/codeburn-repo/general/codeburn-repo-changelog.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-16.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-18.md
---

# Changelog

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use Changelog: Added (macOS) (cont. 4).

## Added (macOS) (cont. 4)

- The Capacity Dock shows today's cache-read tokens and tells you whether each quota window will last to its reset. The Today section gains a provider-scoped cache-read figure beside input, output and calls; a known zero prints as 0 while missing or incomplete historical accounting stays unknown rather than becoming a fabricated zero, and because cache reads were already priced into the burned figure this adds visibility without changing any total. Each quota window also gets a projection, reported in the dock's tooltip and under each bar in the agent-tab quota hover card: Lasts until reset, Runs out in 2d 8h, or, on windows of six hours or less where one burst would make a linear ETA cry wolf, the pace stage the Plan tab uses (On pace, 40% in deficit, 30% in reserve). The projection runs against the window length the provider adapter reports, never a length guessed from the display label, so a monthly cycle whose label happens to read Weekly is still paced against its month; it stays silent early in a window, on an exhausted window, without a reset time or a validated duration, and on stale, disconnected or older-than-ten-minute data. The window cells themselves stay at percent, label and countdown, with up to three windows sharing one row and a fourth wrapping to a second, so the card does not read as clutter. Status snapshot revision 7 invalidates older cached payloads without purging daily history, and no extra polling is introduced. (#1267, #1314, #1353) Thanks @ozymandiashh.

## Added (macOS) (cont. 5)

- The macOS menubar item can show a second line. Settings → General → Display gains a "Second row" switch, off by default, and a picker for what that line shows: quota remaining with its reset countdown for whichever connected provider is nearest its limit, today's all-provider cost, today's total tokens, or the number of running sessions. Both lines render as one attributed title at 9pt with their line height clamped to 10pt, so the pair fits the standard 22pt menu bar, and the second line hides itself whenever its metric has no data yet, leaving the existing single-row figure exactly as it was. This is a deliberately small first slice of the multi-row layout request: no layout editor, no presets, no live preview, no per-item provider or period scoping. The setting persists as CodeBurnMenubarSecondRowEnabled and CodeBurnMenubarSecondRowMetric in the app's own defaults domain alongside the existing menubar period, scope and metric keys. Fixes #1252. (#1308, #1311)

## Added (macOS) (cont. 6)

- The Capacity Dock gauge can report the short usage window instead of the weekly one, without expanding the dock. The resting rail shows one number per provider, and that number was always the weekly (else monthly) billing window. Clicking the provider already resting in the rail now switches its gauge to the provider's short rolling window (Claude's 5-hour limit, Codex's 5-hour or daily window, any Hourly, Daily or session row an adapter reports), and clicking again switches back. The choice is stored per provider under CodeBurnCapacityDockGlanceWindows, so Claude can sit on its 5-hour window while Codex stays weekly, and it survives relaunch. A per-model row such as Weekly · Opus is never read as a short window, a provider that reports only one window keeps the plain click-to-pin behaviour, and a stored horizon the provider stops reporting falls back to the window it does report rather than blanking the gauge to --. The rail's geometry is untouched, VoiceOver and keyboard users get the switch as a named action on the provider cell with the window named in the cell's value, and Escape or a click outside still unpins the dock. Fixes #1243. (#1309)
