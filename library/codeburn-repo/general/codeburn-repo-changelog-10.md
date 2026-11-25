---
title: "Changelog: Added (cont. 2)"
category: general
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md
last_reviewed: 2026-11-25
verified_against: "codeburn@29c1de8 (2026-11-23)"
task: "Use Changelog: Added (cont. 2)."
relates_to:
  - by-subject/codeburn-repo/general/codeburn-repo-changelog.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-9.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-11.md
---

# Changelog

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use Changelog: Added (cont. 2).

## Added (cont. 2)

- Spend has a By branch lens: what each branch and worktree of a project cost. codeburn spend --format branch-json reports project-by-branch attribution and the desktop app draws it with a project picker. The lens is scoped by the Projects filter like every other fetch, so a project the filter hides no longer shows its branches. (#1319) Thanks @ozymandiashh.
- Compare periods puts two date ranges side by side and says what moved. codeburn compare-periods runs a deterministic B-minus-A diff engine, and the desktop app adds a Compare > Periods screen on it: a lead sentence that states the change in plain words, three tiles with their change, both ranges day by day as slim paired bars with a two-row tooltip, and the five biggest movers, with the totals, the normalized view and the coverage notes folded below. Every row drills through to the sessions behind it, carrying the clicked side's range and the contribution's project and model filters, so the destination is the population the row describes. (#1323, #1440, #1446) Thanks @ozymandiashh.
- Compare > Cohorts compares models over an explicit observation population. codeburn compare --format cohort-json with --from, --to, --category and --project-id defines one observation as an edit turn whose behavioural calls carry exactly one model; that model owns the turn, and only its own calls' cost is attributed. A turn that mixes models goes to a shared exclusion ledger with its combined cost, shown on screen rather than dropped, and a sample row opens the session it came from. (#1324) Thanks @ozymandiashh.

## Added (cont. 3)

- The desktop app and the macOS menu bar run in English, French, Japanese, Korean, Simplified Chinese and Traditional Chinese. A Language setting in the desktop Settings picks the language or follows the system, and the menu bar follows the same choice; Settings > General > Language in the menu bar overrides it for CodeBurn alone by writing AppleLanguages into the app's own preferences domain, which is the key System Settings writes too, so the two surfaces are one setting rather than two. Every user-facing string in the renderer goes through a local lookup table, 1,249 keys per language with no framework and no network, and the menu bar reads a Localizable.strings catalog per locale, 626 keys each, whose key *is* the English copy, so an untranslated string degrades to correct English rather than a visible identifier. A completeness gate fails the build when a language is missing a key, when a value is blank, when the format specifiers disagree or when a multi-argument key is not spelled positionally, and a scanner reads the menu bar sources themselves and fails when a user-facing literal never reaches the catalog at all. Fonts fall back per language so Japanese, Korean and both Chinese render their correct glyph forms, and dates and numbers format for the locale with values unchanged. Desktop English output is byte-identical; in the menu bar three display-only date formatters now follow the locale, so EEE MMM d reads Sat, Sep 12 in en_US and Sat 12 Sep in en_GB. Strings the codeburn CLI itself produces stay English until the CLI is localized, which is separate. Closes #1219, #1335. (#1330, #1493) Thanks @ozymandiashh.
