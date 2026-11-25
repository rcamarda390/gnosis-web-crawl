---
title: "Changelog: Fixed (cont. 20)"
category: general
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md
last_reviewed: 2026-11-25
verified_against: "codeburn@29c1de8 (2026-11-23)"
task: "Use Changelog: Fixed (cont. 20)."
relates_to:
  - by-subject/codeburn-repo/general/codeburn-repo-changelog.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-31.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-33.md
---

# Changelog

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use Changelog: Fixed (cont. 20).

## Fixed (cont. 20)

- The desktop header lists every provider CodeBurn detected, not only the ones that billed something this period. hasUsage: false means a tool is installed and was idle in the selected window, which is a reason to grey the row, not to hide it: on Today the picker showed Claude alone while codeburn doctor listed sixteen. Idle providers now appear after the active ones, greyed, in the header picker and the Settings provider list. (#1467)
- A partial first paint no longer replaces the finished numbers on screen. Only persistence checked whether a report was complete; rendering did not. So when the resident serve child re-derived the corpus after the local-day rollover, the partial payloads it served while indexing replaced a complete one: history.daily came back with about 27 cost-bearing rows instead of 125, and the streak, month-to-date and the medians computed off that same array were wrong with it. A finished answer is now never given up for an unfinished one, in the switch memo or on screen; the indexing banner reports the partial instead, and the next complete payload replaces it. The resident child's output memo is also keyed by the local date, so --period today cannot serve yesterday's window for up to five minutes after midnight. (#1467)
- The desktop footer no longer reports a refresh that never happened. The clock read the age of a report snapshot restored from local storage, so a renderer restart made it announce a refresh from the previous day, and the restored payload had no row for today, so the streak pill read 0 beside a heatmap with no gaps. The clock now reports only fetches this run made, says "refreshing" while the first is in flight, and the streak counts from yesterday when today has not started. (#1467)

## Fixed (cont. 21)

- Every period headline in the desktop app comes from one aggregation. Each period held its own payload fetched at its own time, so switching period mixed snapshots minutes apart: the same six months read $20,770.90 on one refresh and $37,683.63 on the next, and Lifetime came back smaller than the six months it contains. The status payload now carries cost and calls for every headline window its live scan covered, the app reads the selected period from the newest generation it holds, and the footer clock is that generation's time. A window the scan did not reach is omitted rather than summed from the cache alone, and a filtered or provider-scoped view always shows its own numbers. (#1467)
- The usage streak is one number for the machine. It was derived from the payload's own period- and provider-narrowed history, so the same pill read 21, 32, 38, 55 or 0 depending on which tab was open. The CLI now emits one streak taken from the hydrated daily cache across every provider. (#1467)
- The Daily spend chart fits its card at every period. Minimum bar width plus gap times the day count overflowed the plot at 6M and Life, so bars drew outside the card and the peak guide pointed at a bar that was not on screen. Bar width and gap step down until the columns fit, a history longer than that folds into whole weeks, and the summary chips read the same series the bars do. (#1467)
- Dropdown menus and popovers are no longer clipped by the card they sit in. The two-layer card anatomy clips its inner surface to keep the rounded corners, which cut the Spend project menu off after three rows. Every anchored surface now renders through a portal, opens under its trigger and flips above it when the space below is too short. (#1467)

## Fixed (cont. 22)

- The Spend "By branch" project picker lists repositories, not checkouts. A repository with a dozen review worktrees and benchmark clones filled the picker with identical rows; checkouts that share a git origin are one entry with the checkout count beside it and their branch rows summed. An identity with no recorded working directory is a session title rather than a project and no longer appears, throwaway checkouts collect under one entry at the bottom, and a project with no branch row in the range is left out. (#1467)
