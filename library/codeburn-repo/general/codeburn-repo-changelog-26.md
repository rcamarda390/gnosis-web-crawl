---
title: "Changelog: Fixed (cont. 6)"
category: general
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md
last_reviewed: 2026-11-25
verified_against: "codeburn@29c1de8 (2026-11-23)"
task: "Use Changelog: Fixed (cont. 6)."
relates_to:
  - by-subject/codeburn-repo/general/codeburn-repo-changelog.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-25.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-27.md
---

# Changelog

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use Changelog: Fixed (cont. 6).

## Fixed (cont. 6)

- Kiro sessions reach sync attribution instead of reporting nothing. All three kiro parsers wired the session's directory to projectPath, but attribution reads session.workingDirectory, so every kiro session failed the trusted-directory check, was dropped before the commit join, and codeburn sync push --attribution reported zero facts at every window. The path was being carried the whole time, just on the field nothing consumed; the parsers emit workingDirectory from the same provider-recorded value now, with a parse-version bump so warm caches re-parse. (#1282) Thanks @Enclavet.
- DeepSeek Harness sessions of every generation are discovered and counted, and a skipped one reaches doctor. Discovery now finds session.jsonl and session.v<N>.jsonl, .zstd included, and takes the numerically highest generation within each session directory, never falling back to an older snapshot when the highest is unreadable or unsupported. v0 and v1 usage events and v2 and v3 embedded assistant streams are parsed, retry usage is preserved, inherited fork usage is excluded, and separate legacy and newer-format sessions all contribute: only multiple generations inside one session directory are alternatives. Every discovery path that drops a session for a format reason now reports it, so doctor no longer says OK while sessions are silently omitted, and on Node below 22.15, which has no built-in zstd, the notice prints once instead of once per session. Fixes #1281. (#1284, #1301) Thanks @xiaozhenliu.

## Fixed (cont. 7)

- The Capacity Dock rings stay fresh when a payload tick is skipped. A background tick skips the whole refresh when the local session directories are unchanged, but quota is server-side state, so a window reset or usage from another machine left the rings stale until the popover was opened. A skipped payload tick still runs the quota half, on the existing HTTPS path and the existing self-throttled cadence, so there are no extra spawns. Dock providers also refresh before the Claude and Codex awaits, so a slow or hung provider no longer delays the dock, and the display-asleep latch is replaced by a live check that cannot stay set forever if a wake event is missed. (#1300)
- A day derived from an incomplete read is no longer frozen below what the sources on disk say. A day is derived into the durable cache once and then frozen behind the watermark, so one parse that missed sources became permanent and the Overview headline read below the Daily Activity rows printed under it. The read path already parses the dates it reports on, so it reconciles the two derivations per date and provider and keeps whichever explains more calls, ties going to the cache. Carry-forward is untouched, nothing live can outbid a day with no surviving source, and the write path is unchanged. Fixes #1217. (#1304) Thanks @therickfactr.
- codeburn export -f json into a folder writes the file inside it. The desktop app passes the folder you picked, and the JSON writer appended .json to it, so choosing ~/Exports produced ~/Exports.json beside the folder rather than a file in it. An existing folder now gets a dated file inside it, codeburn-export-YYYY-MM-DD.json, matching the dated subfolder a CSV export already nests there; a path written with a trailing separator says folder too, and is created if it is not there yet; -o report still writes report.json. (#1511)
