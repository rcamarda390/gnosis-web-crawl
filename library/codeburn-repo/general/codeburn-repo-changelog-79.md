---
title: "Changelog: Added"
category: general
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md
last_reviewed: 2026-11-25
verified_against: "codeburn@29c1de8 (2026-11-23)"
task: "Use Changelog: Added."
relates_to:
  - by-subject/codeburn-repo/general/codeburn-repo-changelog.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-78.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-80.md
---

# Changelog

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use Changelog: Added.

## Added

- Desktop panel fetches drop from seconds to milliseconds. The app, the web dashboard and the macOS menubar now hold one resident codeburn serve process instead of spawning a fresh CLI per panel: the parsed session cache stays warm in memory, panel bursts share one parse, filesystem watches over every provider's discovery roots let a no-change fetch skip the scan entirely, and the web dashboard prefetches every period tab at startup. Cold start, mixed CLI versions and any serve failure all fall back to the exact spawn behavior shipped today, and one-shot CLI output is byte-identical. (#956, #957, #959, #960)
- Spend punchcard in the desktop app. The hour-of-day × weekday spend matrix from the web dashboard, on the Spend page, fed by a dedicated timeline fetch so every other panel keeps its lean payload. (#962)
- Top pull requests in the menubar. The popover shows the period's top three PRs by attributed spend under Models; hidden when the payload carries none. The Workflow strip is retired from the popover — those metrics live in the desktop app, web dashboard and TUI, where there is room to read them. (#962, #963)
- Mouse-wheel scrolling in the terminal dashboard. The viewport enables SGR mouse reporting while mounted (three lines per tick, clicks stay inert, tracking restored on quit); click-drag text selection needs Shift held while the dashboard is open. (#951)
- Credit-metered ChatGPT workspaces (Business / Edu / Enterprise) now show their limit. These plans report no rate-limit windows, so the admin-set monthly allowance from spend_control.individual_limit is shown as a "Monthly usage limit" bar in the desktop app and the menubar. (#833)

## Added (cont. 1)

- Combined-device scope in the desktop Dashboard, mirroring the menu bar. A Local / Combined toggle aggregates paired-device usage in the Overview hero and the menu bar badge, degrading gracefully to the local figure when a peer is unreachable; the badge then shows a dimmed reachable/total marker so a momentary drop to the local number reads as "a peer is unreachable" rather than a glitch. (#866, #867, thanks @marcreynolds)

## Added (CLI)

- Cline CLI provider. The Cline command-line agent (npm cline, 3.x) stores sessions as ~/.cline/data/sessions/<id>/<id>.json + <id>.messages.json, a layout the existing Cline provider never scanned — it requires tasks/<id>/ui_messages.json — so every CLI session was silently reported as $0.00, with no warning even under --verbose. Added as its own cline-cli provider so the shared Cline-family parser (Roo Code, KiloCode, IBM Bob) is untouched; it mirrors the CLI's own root resolution (CLINE_SESSION_DATA_DIR → CLINE_DATA_DIR → CLINE_DIR → ~/.cline) and reports its probed root through codeburn doctor. Per-message cost is metered by the CLI, so cline-cli joins the reported-cost pass-through allowlist rather than being re-priced from tokens. (#874)
- Codex throughput tracking: per-model Tok/s in the dashboard and report, active time excludes tool wait. (#805, thanks @ihearttokyo)
- codeburn sync push --attribution (opt-in): sends git attribution spans — the session→commit correlation from codeburn yield (codeburn.session.attribution and codeburn.commit span types with normalized repo remote, commit SHAs, merged/reverted state, and PR links). Nothing new is sent without the flag; local-only repos and Windows filesystem paths are never emitted as repo identities, and sessions whose project path no longer resolves never inherit the push-time working directory's repo. See docs/sync/README.md "Git attribution".
