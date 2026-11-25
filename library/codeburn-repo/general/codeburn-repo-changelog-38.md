---
title: "Changelog: Fixed (menubar) (cont. 3)"
category: general
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md
last_reviewed: 2026-11-25
verified_against: "codeburn@29c1de8 (2026-11-23)"
task: "Use Changelog: Fixed (menubar) (cont. 3)."
relates_to:
  - by-subject/codeburn-repo/general/codeburn-repo-changelog.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-37.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-39.md
---

# Changelog

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use Changelog: Fixed (menubar) (cont. 3).

## Fixed (menubar) (cont. 3)

- Copilot live quota works for GitHub Enterprise Cloud enterprises on a *.ghe.com host. Both readers hardcoded https://api.github.com/copilot_internal/user and threw away the host their credential came from, so a data-residency enterprise signed in on <tenant>.ghe.com could only ever report available: false with "Temporarily unavailable". A discovered credential now carries its host (hosts.json is keyed by host and newer apps.json files key by <host>:<app id>), and the request follows it: api.github.com for github.com and for any rung that carries no host of its own (an app-name apps.json key, COPILOT_GITHUB_TOKEN / GH_TOKEN / GITHUB_TOKEN, gh auth token, a pasted token), and https://api.<tenant>.ghe.com/copilot_internal/user for an enterprise host. The token and the host always come from the same entry, with github.com preferred when several hosts are signed in and otherwise the first .ghe.com tenant in sorted order; a host neither rule can address, such as a self-hosted GitHub Enterprise Server install, fails with a message naming that host instead of sending the credential to dotcom, and unreachable-host and HTTP failures name the host that was tried. The macOS Settings connection row now says which host answered. Fixes #1286. (#1305) Thanks @ozymandiashh.
- A quota window that resets now refreshes now. The menubar's 30s tick compared the reset times it already holds (Claude's 5-hour and weekly windows, Codex's two windows, every Capacity Dock provider's) against the previous tick, and forces a refresh for the provider whose window just rolled over instead of leaving the pre-reset percentage on screen for up to five minutes. Each reset instant fires once; everything else keeps the existing cadence. (#1360)

## Fixed (menubar) (cont. 4)

- The popover's quota warning can be read in light mode, and says which limit it is warning about. The banner under the tagline painted its text in the same system yellow, orange or red as its 12% pill, so in light mode warning text measured 1.2:1 to 1.4:1 against the pill, and even red reached only 3.0:1; in dark mode red fell to 3.3:1. The pill keeps its hue, and the text and its glyph now take a per-appearance colour for each severity, a deep amber, rust or brick in light mode and a lifted orange or red in dark mode, that measures 5.3:1 or better everywhere. A test holds every severity at WCAG AA (4.5:1) against the pill composited over both ends of the popover's background in both appearances. The sentence also named no window. Its figure is the provider's worst window, so "Claude 70% of quota used" meant the 5-hour limit while Claude's own panel read weekly 34%, and it looked wrong. It now reads Claude · 5-hour 71% · resets in 3h 12m, with the countdown worded exactly as the Capacity Dock words it and one line per provider when several are warning. The countdown is left off when the provider reports no reset time or the reset has already passed. "Over limit" is kept for a window at or past 100%, where it used to cover anything from 90%. The flame's colour and the providers that trigger the banner are unchanged. Fixes #1343. (#1349) Thanks @ozymandiashh.
- The Trend tooltip shows the day's total again under its model breakdown. Provider-filtered history now carries tokens, so with only Claude selected the tooltip header switched to a token count and the day's cost appeared nowhere, and the model rows could not stand in for it because only four of up to five models render. A Total row with the day's cost and tokens now closes the breakdown, as it does in the web dashboard, and the header figure it replaces is shown only for days without a breakdown. Fixes #1433. (#1434) Thanks @ozymandiashh.
