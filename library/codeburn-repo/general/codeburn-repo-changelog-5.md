---
title: "Changelog: Fixed (cont. 4)"
category: general
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md
last_reviewed: 2026-11-25
verified_against: "codeburn@29c1de8 (2026-11-23)"
task: "Use Changelog: Fixed (cont. 4)."
relates_to:
  - by-subject/codeburn-repo/general/codeburn-repo-changelog.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-4.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-6.md
---

# Changelog

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use Changelog: Fixed (cont. 4).

## Fixed (cont. 4)

- Codex no longer counts a rate-limit ping as a call, no longer shows negative output when a counter restarts, and counts fork replays once.
- Goose timestamps are read as UTC, and Kimi subagents are counted per session.
- Cursor stops billing old conversations as today. The workspace map refreshes, each prompt is read from its own row, and a malformed stored value skips one row instead of dropping all of them.
- Cursor agent-only requests now appear, including those past the per-parse lookup limit on a database that stopped changing. JetBrains Copilot turns keep their first day.
- Copilot chat journals next to a trace database count once per chat, Auto mode requests are priced, and JetBrains parsing is linear in the session size.
- Copilot enterprise hosts route correctly, and the Windows path is found.
- The macOS Keychain asks once per action. Reads in the desktop app happen only on an explicit click, the prompt stops at Deny, and unrelated settings changes no longer ask again.
- ZCode token windows use the exact boundary, and an expired Gemini login is reported once instead of on every refresh.
- Cline family tools keep their recorded costs, Antigravity RPC output is counted, and Warp attributes usage to the right day. Zed waits out a busy store instead of showing partial data, and Vercel retries transient errors instead of clearing cached spend.
- Grok Bot keeps requests that slid out of its window through resets and partial slides. Hermes rebuilds keep observation days, Quick Desktop drops estimates once usage is metered, and Warp running exchanges and plan changes are handled.
- The guard no longer blocks normal test loops or polling, and the agent cannot lift the stop itself. A loop stop stays in place after a deny, failing polls may wait, and env and multi-line waits are counted.
- Ultrafast calls survive cache upgrades, rows are restored on a busy read, and a stale status snapshot is never replayed.

## Fixed (cont. 5)

- Day totals fill missing sealed days for every provider, model aliases are part of the daily-cache hash, and the weekly budget covers seven days.
- Placeholder calls count only their estimated output as estimated spend.
- A tool or model named constructor or toString no longer crashes the parse. A config file with a syntax error is no longer wiped, and plugin names are checked before removal.
- Optimize counts a transcript line read before its newline once.
- Currency labels follow the selected currency in the macOS menu bar, and the GNOME budget alert no longer applies the exchange rate twice.
- Codex native tool events are attributed to their tools. Thanks @uttamdeb.
- Bundled model prices refreshed from the upstream list with rules that keep an upstream reshuffle from repricing a model: retired rows keep their last price, a maker's price wins only when it is not an outlier, and a tier upstream dropped stays while the model's base price is unchanged.

## 0.9.27 - 2026-10-11

### Added
- One-click updates on every surface. codeburn update updates the CLI, the menu bar app and the desktop app in one go. --check lists what is out of date, and --json gives a stable result for scripts. (#1740)
- The desktop app updates itself and its companions. Click Update: it downloads and restarts on its own, and after the restart the CLI and the menu bar follow. Replacing the app by hand does the same. (#1741)
- The menu bar update pill updates everything through codeburn update, and checks every 6 hours. (#1742)
- The Windows tray updates the CLI through codeburn update, for Store and installer installs. (#1743)
- Download links always point at the latest release. (#1740)

### Fixed
- A menu bar download could crash the desktop app's update when the server closed the connection mid-download. (#1745)
- Releases publish npm first, so an update never points at a CLI version npm does not serve yet. (#1740)
