---
title: "Changelog: Added (Desktop & Menubar) (cont. 1)"
category: general
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md
last_reviewed: 2026-11-25
verified_against: "codeburn@29c1de8 (2026-11-23)"
task: "Use Changelog: Added (Desktop & Menubar) (cont. 1)."
relates_to:
  - by-subject/codeburn-repo/general/codeburn-repo-changelog.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-59.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-61.md
---

# Changelog

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use Changelog: Added (Desktop & Menubar) (cont. 1).

## Added (Desktop & Menubar) (cont. 1)

- The macOS menubar reaches quota parity with the desktop app, and gets a System Settings-style Settings window. The three providers above are ported into the menubar read-only from the app's Electron services, on the same load-state machine Kimi, Claude and Codex already use: Gemini through Code Assist and ~/.gemini/oauth_creds.json (in-memory refresh only, handling Google's CLI-OAuth tier retirement), Copilot through copilot_internal/user and the editor plugin token in ~/.config/github-copilot (preferring the github.com host), and Antigravity through ps+lsof discovery and Connect-RPC probes over loopback HTTPS with the self-signed-certificate trust override scoped strictly to 127.0.0.1. Settings is rebuilt as a System Settings-style window: a fixed 260pt sidebar with native search, SF Symbol gradient chips, independently sourced provider marks with connected dots and an N-on counter, and a grouped About pane whose Updates row is wired to the existing update checker. The window is resizable and fullscreen-capable, titles itself after the visible pane, and recenters when it would be restored off-screen. Alongside it: an animated flame-gradient wordmark in the popover header at parity with the site, respecting Reduce Motion; the website's binary 0101 flame as the app icon, the full-colour flame in the About hero and a solid silhouette in the About sidebar row; one tagline everywhere; and em-dashes removed from UI copy. package-app.sh now ships the SwiftPM resource bundle inside the .app - without it Bundle.module aborts at the first icon render, which the release workflow would have shipped. (#1133)

## Changed

- Report, sessions, overview, compare, export, report JSON and menubar localModelSavings now use billableOutputTokens for displayed output. Cost already did. Exclusive providers (Grok and the rest) were under-reporting output by exactly their reasoning tokens; optimize added reasoning on top of output for the inclusive set {claude, codex, copilot} and double-counted it. Displayed aggregates now bill per call while the provider is known, joined onto an existing modelBreakdown key (parser short name first, then the raw id) so a leftover raw-id bucket cannot mint a $0 Opus 4.8 Unpriced orphan. Daily cache v28 re-derives finalized days so report matches the live parse. Thanks @saulcanina. (#1115)

## Changed (cont. 1)

- The desktop app's cold start paints as soon as the selected period is readable, instead of after the whole history. The resident codeburn serve child now does for its JSON clients what the TUI got in #1107: on a cold cache it answers the first status --format menubar-json from the files whose mtime allows them to hold data the requested period can show (the same floor and 48h clock-skew margin), then indexes the rest behind the answer. The payload says so in-band through a new optional hydration: { complete, indexedFiles, totalFiles } block, and the desktop app and web dashboard render indexing history · N/M files · totals below cover what is indexed so far until it reports complete: true. On a 21k-file corpus the app's first payload lands in 7.3s instead of 31.3s, fully indexed at 36.2s. Only the resident serve process ever emits hydration, and only it may answer partially - its clients poll, so they converge. Every one-shot output is unchanged and always a full parse: --format json/csv/markdown, report, sessions, models, MCP, the Swift menubar and GNOME clients, and the desktop app's own spawn fallback, none of which have a second poll to converge with. Absence of hydration therefore always means complete, which is also what an older CLI's payload means. It is not stale (#1100) and never sets it: a first paint is fresh but partial, where a stale payload is complete but old. Nothing is stamped complete until the fill has actually parsed everything, so a process killed mid-fill comes back cold and finishes the job. (#1110)
