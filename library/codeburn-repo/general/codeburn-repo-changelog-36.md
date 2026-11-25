---
title: "Changelog: Fixed (cont. 30)"
category: general
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md
last_reviewed: 2026-11-25
verified_against: "codeburn@29c1de8 (2026-11-23)"
task: "Use Changelog: Fixed (cont. 30)."
relates_to:
  - by-subject/codeburn-repo/general/codeburn-repo-changelog.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-35.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-37.md
---

# Changelog

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use Changelog: Fixed (cont. 30).

## Fixed (cont. 30)

- A save is never held back for a provider whose cache entry is the only record of the spend. The resident process holds shard writes for up to 90 seconds, with an exception for durable-source providers that recognised Copilot by name alone. Amazon Quick Desktop is the same class, soft-deleting sessions from its own database, and its cache section already carried the durable flag; the hold check honours that flag now, matching the two other durable checks on the same path, so a hard kill inside the hold window cannot drop its spend. (#1514)
- Exporting with a single provider selected no longer fails silently. The desktop dropdown offered provider display names while the CLI takes provider ids, so the export ran under a name the CLI did not know and wrote nothing without saying so. The ids are passed now, and a failed export raises a toast instead of nothing. (#1517)
- First paint warms one period instead of forty-two reports. The prefetch warmed six periods across seven reports each, ran again on later poll cycles and kept going while the window was hidden: on a real install that was about 18 CPU-seconds a minute for five minutes and up to 2.8 GB. It now warms only the selected period, only while the window is visible, runs once, and keeps a finished warm across poll cycles. Measured idle on the same install after the first load: 0.0 to 0.8 CPU-seconds a minute, and 1.5 GB down to about 0.5 GB. (#1517)
- Nine Settings actions that failed silently now say so. Their setters swallowed the rejection, so a write that never reached disk looked like it had worked; each one raises a toast on failure. (#1517)

## Fixed (cont. 31)

- The Claude plan card no longer claims "Not connected" before the keychain has been read. Not-yet-read is its own state now, with a Check now button, and a forced refresh no longer joins the background fetch it has just aborted, so the click gets an answer rather than waiting on a dead poll. Keychain-denied guidance survives the next poll instead of being overwritten by it. (#1517)
- Retry tax is the cost of the edit turns that needed a retry, and can no longer exceed what you spent. It was retries multiplied by the average cost of an edit turn, which on a real corpus reported 114 percent of total spend. It is the cost of the edit turns that contained a retry now. No money total moves: a leaf diff on real data shows only the retry-tax leaves changing, and report -p month has zero differences. (#1517)

## Fixed (menubar)

- The menubar refreshes usage within five minutes while a session is running, instead of up to thirty. The background change guard only stats directories, so a session appending to its transcript looked unchanged and the app skipped every refresh for half an hour; the skip now lasts at most five minutes, and the Kimi Code session store joined the watched roots. (#1356)
- The Capacity Dock card lists running sessions for providers whose CLI id differs from the dock id. The card matched live rows against the dock's own identifier ("kimi"), while the CLI reports "kimicode", so a running Kimi Code session read "none running"; the card now matches the provider's payload ids, which also lets the Cursor card count cursor-agent sessions. (#1357)
