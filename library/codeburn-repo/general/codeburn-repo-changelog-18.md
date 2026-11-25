---
title: "Changelog: Added (Windows)"
category: general
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md
last_reviewed: 2026-11-25
verified_against: "codeburn@29c1de8 (2026-11-23)"
task: "Use Changelog: Added (Windows)."
relates_to:
  - by-subject/codeburn-repo/general/codeburn-repo-changelog.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-17.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-19.md
---

# Changelog

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use Changelog: Added (Windows).

## Added (Windows)

- The Windows tray app is installed and configured from a card on the desktop app's Plugins page, the way the macOS menu bar is. The card installs, updates, opens, quits and uninstalls the tray companion, shows a Running dot with the installed version, carries the Capacity Dock switch, and opens the tray's own settings in the desktop app's Menu bar pane; the two switches that used to sit in the sidebar corner are gone. codeburn menubar --uninstall reads the product code from the install marker or the uninstall registry and runs msiexec /x. A failed removal never forgets a still-installed app, a cancelled elevation prompt is a no-op rather than a red failure, and a dev build sorts below any release, so a staged release still lights Update and a dev build never does. Exercised live on a Windows 11 x64 machine through a real MSI install. (#1507)
- CodeBurn on Windows reads the agents you run inside WSL. An agent running in a distro writes its history to the distro's Linux home, not to the Windows user profile, so a Windows-only scan reported nothing for it. Each running distro's home directories are now extra provider roots for Claude Code and Codex, merged with the Windows sessions and read only. Only running distros are scanned by default, because reaching into a stopped one starts it: CODEBURN_WSL=all opts into stopped distros and off never runs wsl.exe at all. A distro that is not running is an unreachable root rather than a deleted transcript, so its usage keeps counting out of the cache and comes straight back when the distro starts, while a transcript actually deleted under a reachable home is evicted normally. codeburn doctor lists every WSL root it probed. Closes #1059. (#1062)

## Changed

- The resident codeburn serve process gives its memory back once the cold start is over. On a first run the desktop's serve child parses the whole corpus to seal the daily summaries, and then kept every byte of what it read: an unscoped session cache the load memo served to every later request whatever range it asked for, and the lifetime parse trees, with nothing to retire them once the polls stopped. On a 170 MB shard set that was 2,198 MB resident, unchanged across ten minutes of idle, against 364 MB of live heap. The cold start now releases what it can re-read from disk the moment its summaries are written, so the poll that follows loads only the month shards its own range covers (141,154 cached calls resident, down to 90,094; five lifetime parse trees, down to one day's), and then collects, because V8 hands the pages back only on a later collection and returns none of them on its own. Steady resident after a cold start falls from 2,198 MB to 700 MB, and a warm start, which has no fill to release after but the same opening burst behind it, from 900 MB to 781 MB. Nothing is dropped that the cache is the only record of: a held shard-publish window is published before the release, not discarded, and a durable provider's section never waits in that window at all. Answers are unchanged, every period is leaf-identical to before, cold and warm, and a poll costs the same; the whole cost is a one-off 1.6 CPU-seconds of collection after a cold start. (#1511)
