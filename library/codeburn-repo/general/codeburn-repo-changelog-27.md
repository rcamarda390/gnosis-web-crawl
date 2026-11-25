---
title: "Changelog: Fixed (cont. 8)"
category: general
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md
last_reviewed: 2026-11-25
verified_against: "codeburn@29c1de8 (2026-11-23)"
task: "Use Changelog: Fixed (cont. 8)."
relates_to:
  - by-subject/codeburn-repo/general/codeburn-repo-changelog.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-26.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-28.md
---

# Changelog

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use Changelog: Fixed (cont. 8).

## Fixed (cont. 8)

- codeburn menubar replaces the copy you already have instead of adding a second one. The installer only ever looked at ~/Applications, so a CodeBurnMenubar.app in /Applications was left where it was and a second bundle, with its own login item, appeared alongside it. The install now goes to whichever copy is already there, in the same order the desktop app's Menu bar card looks. A folder it cannot write to is never escalated into: the install falls back to ~/Applications, the old copy is asked to quit, and it is named on stdout for you to move to the Trash. (#1511)
- The export toast names the file or folder that was actually written. Both formats put the export inside the folder you pick, so the toast reported a path with nothing at it; it now reads the path the CLI prints. (#1511)

## Fixed (cont. 9)

- codeburn yield stops calling work abandoned that shipped through a merge the session's window missed. A session was labeled abandoned when no commit credited to it landed on main, but commits are credited by timestamp window, so a feature branch merged after the session ended, or merged as a GitHub squash, which lands the work under a brand-new SHA the window can never see, left fully shipped sessions reading as dead. When the session logs record the git branch it ran on (Claude Code captures this per turn; most providers do not), yield now rescues a session whose branch demonstrably shipped through a squash merge: the branch carries commits of its own, its tip's tree hash matches a commit on main (the squashed tree is byte-identical to the branch tip, with the tip different from the branch's base so an untouched or self-reverted branch cannot match), and at least one of those commits was made inside the session's own window, so the session contributed the work rather than merely having run on the branch. Every matching ref is examined (a stale local copy cannot hide a merged remote-tracking one). Abandoned and ambiguous sessions rescue to productive; reverted keeps its verdict, which already describes shipped-then-undone work. The rescue is confined to computeYield: sync attribution records keep the pure timestamp-window methodology, and the JSON methodology field is unchanged for compat. Fixes #1442. (#1476) Thanks @ozymandiashh.

## Fixed (cont. 10)

- Usage that prices at $0 is named instead of invisible, on the CLI and on every surface that already carried the count. codeburn models's default table drops every row under its $0.01 floor with nothing in the flow saying so. On the machine #1420 documents, 429.1M tokens across three routed models were absent from the table and the footer, and --unpriced was the only reveal, with no hint it existed. The default table keeps its floor and its numbers, but prints one line naming what the floor hid, 3 more models price at $0 (429.1M tok), pointing at codeburn models --unpriced to see them, also when the floor dropped every row and the table read "No model usage found"; an explicit --min-cost is the user's own cut and stays silent, and json, csv and markdown stay machine-clean. The menubar payload has carried an unpricedModels block since #638, but the popover, the tray and the dashboard never rendered it: the macOS popover's Models section, the Windows tray's Models section and the web dashboard's Top models panel each render one secondary line, N models unpriced, counted at $0 · M tokens, the wording the compare view and the MCP tables already use, with the exact ids, calls and token counts in the popover's accessibility label and the ids with their call counts in the tray row's tooltip. The popover line is localized (en, zh-Hans); older payloads without the block render exactly as before, and the desktop app is unchanged: its table already shows unpriced rows dimmed (#1443, #1474) and its compare view already lists the block. Fixes #1420. (#1491) Thanks @ozymandiashh.
