---
title: "Changelog: Changed (cont. 2)"
category: general
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md
last_reviewed: 2026-11-25
verified_against: "codeburn@29c1de8 (2026-11-23)"
task: "Use Changelog: Changed (cont. 2)."
relates_to:
  - by-subject/codeburn-repo/general/codeburn-repo-changelog.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-19.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-21.md
---

# Changelog

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use Changelog: Changed (cont. 2).

## Changed (cont. 2)

- Vercel AI Gateway spend is no longer added to your totals, because it was being counted twice. The gateway's reporting API returns one row per day per model: a cost, a token count and a request_count, with no request ids, no timestamps and no attribution. The requests behind those rows came from the local tools you pointed at the gateway (Claude Code via ANTHROPIC_BASE_URL, Codex, OpenCode, Cline/Kilo, Cursor), and every one of those tools writes its own session file that CodeBurn already parses. Nothing in a gateway row can be matched against those sessions, so there is no way to reconcile the two, which meant every headline, model row, daily row and history point carried the same spend twice for anyone with a gateway credential. If you use the gateway, your headline totals will go down. The gateway is still shown, always: its own provider row carries the full amount (marked "not in total" in the desktop app), the JSON report gains overview.excludedGatewayCost when something is excluded, and the terminal report and dashboard print a one-line footnote. --provider vercel-gateway is unaffected and reports the full amount. The rule lives in one place, the parse that every surface reads, so models, sessions, export, compare, compare-periods, spend, yield, audit, budget, the Ink dashboard's panels and the Teams sync push all agree with the headline instead of each report deciding for itself, and no detail panel (By tool, Top models, Top projects, By activity, the JSON projects[]) lists spend the total beside it is not counting. The gateway still appears once, clearly labelled: its own By tool row with no share, its own provider row in the payload and in --format json (overview.excludedProviders), and a one-line footnote under any total that left it out. The daily cache and the session cache are the deliberate exception: they keep storing the gateway slice, because a past day's aggregate row can never be fetched again. To count it in totals anyway, run codeburn gateway-totals include (exclude to undo, no argument to see the current setting). The exclusion is read-side only (the daily cache still seals the gateway slice on every day), so turning it on applies retroactively to sealed days without re-fetching anything, which matters because a gateway row cannot be re-derived from disk. Also fixed alongside it: request_count was parsed and then ignored, so a day+model row with 300 requests counted as one call; the gateway's call count now reflects the real figure on every surface. (#1511)

## Changed (cont. 3)

- A Hermes mid-session price change lands on the day it is observed, and sealed days are never rewritten. This was already the behaviour; it is now the stated rule, documented where the observation is stamped (src/providers/hermes.ts). (#1511)
- An open desktop window only refreshes the headline at the live cadence; the slower sections moved to slower tiers. Every refresh used to spawn a fresh act report process, run a yield pass and run a full optimize scan. The headline poll now asks for neither optimize findings nor a fresh act report; act report refreshes on mount, on a manual refresh and every 10 minutes, yield every 5, and the optimize scan runs at most once a day per query scope, stored with the time it was computed, reused only on the same local day, and re-asked for on the first render of a new local day so a window left open across midnight does not keep yesterday's savings under Today. A figure that is not live says how old it is, a failed scan shows its error instead of scanning forever, and no stored scan means no savings clause rather than a zero. On battery the live interval doubles, and arming a new cadence no longer refetches everything. The window also stops polling and animating while it is hidden and catches up the moment it comes back. Measured for an open window: 65 to 70 percent less CPU while a session is being written, 84 to 91 percent less when idle, with every CodeBurn process at 0 percent while hidden. (#1496, #1511)
