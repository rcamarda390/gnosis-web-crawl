---
title: "Sessions & Pull Requests"
category: general
audience: agent
tags: ["codeburn"]
source_url: https://codeburn.app/docs/sessions
last_reviewed: 2026-11-25
verified_against: "codeburn.app/docs snapshot 2026-10-12"
task: "Use Sessions & Pull Requests."
relates_to:
  - by-subject/codeburn/general/codeburn-sessions-2.md
---

# Sessions & Pull Requests

> Source: https://codeburn.app/docs/sessions · Verified against: codeburn.app/docs snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Sessions & Pull Requests.

Every session with its cost, why a Claude Code session cost what it did, spend per pull request, and a token audit trail.

## In the terminal

```
codeburn sessions                  # interactive browser, last 30 days
codeburn sessions -p week          # a different period
codeburn sessions --no-pager       # print the whole table instead
codeburn sessions --format json    # scriptable output
codeburn sessions --by-pr          # group spend by pull request
codeburn sessions --by-work-unit   # fold delegated sessions under their root
codeburn sessions --id <id> --why  # why one Claude Code session cost what it did
```

The table has one row per session: Started, Session, Project, Provider, Models, Cost, Calls and Turns, plus a Saved column when local-model savings are present. Rows are sorted newest first, and the footer gives the session count and the total. Subagent sessions the provider recorded fold into their parent's row. Their cost, calls, turns and tokens are already inside the parent, so only rows move and totals stay the same.

| Flag | Description |
| --- | --- |
| -p, --period <period> | today, week, 30days, month, all, lifetime (default 30days) |
| --from <date> / --to <date> | Custom range (YYYY-MM-DD) |
| --provider <provider> | Filter by provider (default all) |
| --project <name> / --exclude <name> | Show or hide projects matching a name (repeatable) |
| --route <route> | Filter by billing route, for example direct (which includes unknown) |
| --billing <mode> | metered or subscription |
| --format <format> | table or json |
| --by-pr | Group spend by pull request (see [Pull requests](by-subject/codeburn/general/codeburn-sessions.md)) |
| --by-work-unit | Group sessions into provider-recorded work units |
| --contributions | JSON only: attach per-session contribution segments |
| --id <id> --why | Explain one Claude Code session (see [below](by-subject/codeburn/general/codeburn-sessions.md)) |
| --no-pager | Print the complete table instead of opening the interactive browser |

## In the terminal (cont. 1)

Some flags only work together. --why needs --id. --by-work-unit cannot be combined with --route or --billing. --contributions needs plain --format json, without --by-pr or --by-work-unit.

The interactive browser opens only for --format table in a terminal, without --by-pr, --by-work-unit or --no-pager. Piping the output prints a plain table. In the browser, use the arrow keys or j and k to move, / to search, p to switch provider, Enter to show details and q to quit.

With --format json, each row has sessionId, title, project, provider, models, cost, estimatedCost, isEstimated, savingsUSD, calls, turns, inputTokens, outputTokens, cacheReadTokens, cacheWriteTokens, startedAt, endedAt and durationMs. A parent row also has a subagents array with the folded rows.

## In the desktop app

- Sort: Cost (the default), Recent, Turns or Tokens. Tokens means input plus output tokens.
- Filter: a row of provider buttons, All plus every provider found on this machine. Group by provider is on by default and adds a header with each provider's session count and cost.
- Search: the box ("Search project, model, or id") matches the session title, project, session id and models, and the titles and ids of folded subagents.
- Summary line: the session count, then + N subagents when rows have folded subagents, then the cost and the tokens of what is shown. Search narrows the summary too.
- Rows: the title (or the project when there is none), the start of the session id, N subagents when some are folded in, the day, models, turns, cost and tokens. The first 120 rows show, and Show 120 more loads the next ones.

When you open the list from another view (a day, model, category, project or pull request), the list keeps that selection. The Cost column then shows what each session contributed to the selection, the summary adds the full cost of those sessions, and it counts sessions that could not be attributed to the selection.

Clicking a Claude Code session opens [Why did this session cost this](by-subject/codeburn/general/codeburn-sessions.md). Clicking any other session opens the session drawer.
