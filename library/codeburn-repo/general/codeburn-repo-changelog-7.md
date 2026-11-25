---
title: "Changelog: Added (macOS)"
category: general
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md
last_reviewed: 2026-11-25
verified_against: "codeburn@29c1de8 (2026-11-23)"
task: "Use Changelog: Added (macOS)."
relates_to:
  - by-subject/codeburn-repo/general/codeburn-repo-changelog.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-6.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-8.md
---

# Changelog

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use Changelog: Added (macOS).

## Added (macOS)

- Menu bar release is signed and notarized in CI, updates are pinned to our team, and the update feed is fixed. (#1684, #1731)
- Menu bar one-click update picks brew or npm from the CLI's real path. (#1563)
- Opening a provider's settings checks that provider, and the Capacity Dock keeps its order when a provider connects. (#1735)
- One Claude ring per config directory in the Capacity Dock. (#1570)
- Dock settings: keep every ring out at rest, and choose the hover bubble surface. (#1560, #1573)

## Added (Windows)

- One-click Update then Restart for the desktop app and the Windows tray. (#1685)
- Windows tray in Simplified Chinese. (#1608)
- Windows Store installs get no GitHub update offer, and codeburn menubar opens the Store copy. (#1549)
- Windows finds the CLI under a relocated Volta folder, reads the Claude login from running WSL distros, and finds Mistral Vibe sessions in WSL homes. (#1534, #1554, #1681)

## Added (Linux)

- GNOME indicator shows combined usage from paired devices. (#1566)

## Changed

- Roo Code support is removed. The project is archived; Roo spend no longer shows. (#1551)
- Session cache is stored in day pieces and ranged reports load only what the range needs. On a heavy corpus, overview -p today went from about 3.1 s and 690 MB to 0.8 s and 560 MB. Figures are unchanged. (#1550, #1542)
- Cursor, Codex and Devin are faster. JSON and menu bar answers no longer wait on cursor.com (menubar-json first output 5.8-7.1 s to 0.7 s on one test), Codex fork parents are read once per process, Devin reads only the metadata fields it uses, and model display names are memoized. (#1724, #1725, #1726, #1727)
- Flat subscriptions past their price read as API value, not as an overage bill. (#1723)
- Desktop reports a missing bundled CLI differently from a refused one, and its "CLI not found" panel gives app advice instead of npm. (#1700, #1701)
- Older menu bar apps load again after a CLI update, and Update restarts the app. (#1548)
- README rewritten as a story; the reference manual moved to docs. (#1527)

## Fixed (money)

- Opus 5.5 offline prices: input $5 to $4, output $25 to $20, cache read $0.50 to $0.20 per million. (#1537)
- Export days match the report, an invented cache-write premium is gone, and two pricing fixes. (#1544)
- Long-context tiers: Codex calls above 272k use the long-context price (cache writes count toward the threshold), and Claude calls use Anthropic's tiers (Haiku 5.5 above 100k). (#1478, #1706, #1716)
- Codex: Fast-mode turns at priority rates (was a 2 to 2.5x undercount), Auto Review priced by date (was overstated 2x to 25x), Flex tier prices, forked sessions keep their real work, response usage counted once, no-timestamp and queued-prompt fixes. (#1628, #1641, #1642, #1569, #1678, #1571, #1582)
- Cursor: Cursor Agent counts every assistant message; CLI sessions in store.db are counted; billed CLI sessions are not counted twice; IDE chat transcripts are no longer counted by both cursor and cursor-agent; stale cursor-agent slices are dropped on days an import covers; the parse always reads the full lookback (a narrow run used to leave wider ranges with 2 calls and $0.06 instead of 1,680 and $16.01 on one machine). (#1513, #1556, #1654, #1717, #1710, #1718, #1634, #1698)
- Copilot: agent-host requests and unclosed JetBrains sessions counted, chat-session journals regain input tokens, JetBrains claude-opus-4.7 priced at $5/$25 instead of Sonnet rates, older VS Code chat sessions read. (#1651, #1652, #1607, #1705, #1232)
- Crush keeps the cost it recorded (it showed about a twelfth before). Cline CLI no longer bills cache tokens twice. OMP side calls are counted. (#1618, #1675, #1575)
- OpenCode: Vertex sessions no longer show $0, and OpenCode 2 users who upgraded from 1.x get their older history back. (#1552, #1543)
