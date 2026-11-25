---
title: "Changelog: Fixed (cont. 23)"
category: general
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md
last_reviewed: 2026-11-25
verified_against: "codeburn@29c1de8 (2026-11-23)"
task: "Use Changelog: Fixed (cont. 23)."
relates_to:
  - by-subject/codeburn-repo/general/codeburn-repo-changelog.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-32.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-34.md
---

# Changelog

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use Changelog: Fixed (cont. 23).

## Fixed (cont. 23)

- A period switch in the desktop app no longer re-reads every session transcript in the window. The optimize detectors run their own scan of every Claude transcript overlapping the period, separate from the parse, and it was re-read in full on every request - about six of the seven seconds a warm 30-day switch cost. A resident codeburn serve --stdio process now keeps each scanned file, keyed by the file's path and the range it was scanned for, so only files written since the last request are read again - and a file that was merely appended to, which is what a live transcript is, is read from the byte after the last complete line the previous read consumed rather than from the top, with the new lines merged into what was already scanned. A file that shrank, or whose first 4KB no longer hash to what they did when the offset was taken, is read in full instead; a line a writer has not finished is left for the next read; the recency flag every detector reads is stamped after the scan rather than during it, so a kept file is not pinned to the cutoff it was first read under, and the whole scan now shares one cutoff instead of taking a fresh clock reading per file. The memo is bounded by what it really retains, evicted by age and least-recent use, and dropped with the other in-memory memos when the process passes its resident-set guard. A file is scanned once into everything the detectors can ask of it, each item carrying the instant it happened, and the period's filter is applied to that record at query time - so one stored scan answers every period instead of each period holding its own copy and evicting the others. Measured on a 7GB corpus with the argv the desktop actually sends, with a session written between every request: rotating 7D to 30D to 6M, status --format menubar-json goes from 2933ms to 1534ms, 7902ms to 4586ms and 9167ms to 5174ms, with peak resident memory 1819MB against 2904MB. Staying on one period, 30D goes from 7253ms to 2387ms when an existing transcript is appended to (medians of 8; the branch's own spread is 0.6s to 3.1s, depending on how much was written between two requests) and from 7212ms to 2044ms when each request creates a new session file. A repeat of a query whose watched roots have not changed at all is answered from the memo outright. What is left of a warm 30D switch is split between rebuilding the period's sessions and running the detectors over it, neither of which reads a file. No cache format changed, so no cache version was bumped, and every payload is byte-identical to before. (#1467)

## Fixed (cont. 24)

- The resident codeburn serve --stdio process stopped re-deriving every period on every request. The desktop app's server keeps a memo per query and reuses it while no watched session root has changed, but SQLite rewrites a database's shared-memory index when it is *read*, so opening a provider database under a watched root reported a change: CodeBurn invalidated, on every request, the memo it had just produced. -shm writes are now ignored (a real write still lands in the database or its WAL, both watched), so a repeat query on an unchanged corpus is answered from the memo instead of re-deriving the whole period. Two further changes cut what a period switch costs when the corpus *has* changed: a change is now scoped to the days the changed file itself can hold (the days between its creation and its last write), so a finalized past range keeps its result when only today's sessions were written; and loaded cache shards stay parsed in the process, keyed by the shard file name (which carries a fresh nonce on every write, so a name that is still published names the same bytes), bounded by held bytes and evicted by age and least-recent use, so widening the range from 30 days to six months reads only the months it has not read yet. On a 7GB corpus a warm report --format json --period 30days goes from 2294ms to 1337ms and --period all from 3139ms to 1907ms; a repeat of a query whose watched roots have not changed since is answered from the memo rather than re-derived. No cache format changed, so no cache version was bumped; every payload is byte-identical to before. (#1467)
