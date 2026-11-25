---
title: "Changelog: Fixed (cont. 11)"
category: general
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md
last_reviewed: 2026-11-25
verified_against: "codeburn@29c1de8 (2026-11-23)"
task: "Use Changelog: Fixed (cont. 11)."
relates_to:
  - by-subject/codeburn-repo/general/codeburn-repo-changelog.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-27.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-29.md
---

# Changelog

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use Changelog: Fixed (cont. 11).

## Fixed (cont. 11)

- The Models table shows every model that ran, including the ones under a cent. The CLI's models command defaults minCost to $0.01, and the desktop bridge passed neither --min-cost nor --unpriced, so the table silently dropped every row below a cent, which by construction excluded every unpriced row too (a 0 >= 0.01 filter), leaving #1443's dimming and add-alias affordances unreachable in the shipped app. codeburn:getModels now passes --min-cost 0 (and the demo bridge mirrors it), so sub-cent and unpriced rows arrive and render with their existing dim treatment; on a real lifetime corpus that recovers 10 rows and 2,160 calls the default filter hid (43 → 53 rows, verified in both themes). A row priced between $0.00 and $0.01 renders as "$0.00" without dimming: it is genuinely priced, just below the display floor. Fixes #1465. (#1474) Thanks @ozymandiashh.
- OpenCode sessions stay counted after you archive them in the app. The provider's discovery query and its recursive subtree walks all filtered on time_archived IS NULL, with no stated reason, so archiving a session in OpenCode made it vanish from the sessions list, from per-project views, and from any cache rebuild, and on a fresh parse the lifetime totals themselves dropped. OpenCode's archive is organizational: the rows stay in the database, so the filters are gone and archived roots and children parse like any other session (verified against a copy of a real OpenCode database: three archived roots stopped exactly three sessions and 656 calls from counting). Kilo Code shares this parser and is covered by the same change. Both providers' parse versions move so a warm cache re-derives: an archived root came back on its own (it was evicted as an undiscovered source), but a root whose child was archived stayed a present, unchanged source and kept serving the parse that dropped the child. Fixes #1362. (#1475) Thanks @ozymandiashh.

## Fixed (cont. 12)

- OpenCode 2.x sessions show up again. OpenCode 2.x (mainline since 2.0.3) writes sessions to a new session_v2 table and messages to session_message, tagged by type and ordered by sequence, while the old session/message/part tables freeze at upgrade, so every session created after the upgrade was invisible. CodeBurn now branches per database on what actually exists: when the 2.x tables are there they are read and the frozen legacy tables are ignored, otherwise the legacy path runs exactly as before. Compaction requests keep their own cost and tokens counted, as they were on 1.x. Refs #1293. (#1436) Thanks @ozymandiashh.
- An OpenCode 2.x database that was upgraded in place keeps its pre-upgrade history. The legacy session, message and part tables freeze at upgrade while new work goes to session_v2 and session_message, and discovery detected the v2 generation and read only that, so every session created before the upgrade that never migrated was silently dropped and lifetime totals were undercounted by exactly that frozen history. Legacy top-level sessions whose id is absent from session_v2 are listed too now and read from the legacy tables, while v2 sessions keep coming from session_message; a session present in both generations is listed once and resolves to v2, never summed and never read from the stale legacy row. A legacy-only database is unchanged and reports byte-identically. Fixes #1293. (#1488)
