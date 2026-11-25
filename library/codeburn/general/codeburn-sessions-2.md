---
title: "Sessions & Pull Requests: Session drawer"
category: general
audience: agent
tags: ["codeburn"]
source_url: https://codeburn.app/docs/sessions
last_reviewed: 2026-11-25
verified_against: "codeburn.app/docs snapshot 2026-10-12"
task: "Use Sessions & Pull Requests: Session drawer."
relates_to:
  - by-subject/codeburn/general/codeburn-sessions.md
  - by-subject/codeburn/general/codeburn-sessions-3.md
---

# Sessions & Pull Requests

> Source: https://codeburn.app/docs/sessions · Verified against: codeburn.app/docs snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Sessions & Pull Requests: Session drawer.

## Session drawer

The drawer starts with one sentence: "This session cost $4.20, about 2.3x your usual." Your usual is the median cost of the sessions the list is showing right now. It needs at least five sessions, and the comparison is left out above 100x. Below 0.1x it says "a fraction of your usual".

| Item | What it shows |
| --- | --- |
| Cost | The session cost, compared with your median. Under a selection, what the session added to it, "of $X total". |
| Turns | The turn count, with the number of calls under it. |
| Duration | Wall clock time from first to last activity. When there is none, a Calls tile shows the API calls instead. |
| Models | Cost per model. |
| Task categories | Cost per task category. |
| Subagents | "N subagents, $X": the folded subagent sessions, most expensive first, up to 20 listed. |
| Input, Output | Tokens sent and tokens generated. |
| Cache read | Tokens read from the prompt cache, with the hit rate: cache reads divided by input plus cache reads. |
| Cache write | Tokens written to the cache. |
| Branches | Cost per git branch, carried across turns. Claude sessions only. |
| Days | Cost per day, when the session spans more than one day. |
| Pull requests | Cost per pull request, linked to the PR. A turn tied to several PRs is split evenly between them. ~ marks an approximate share. |
| Not tied to a specific PR | Spend from turns that had no pull request. |
| Saved vs baseline | What local models saved in this session, or "none this session". |

Tokens, branches and pull requests sit in folds you open. The branches fold stays hidden when the only branch is main and there are no pull requests. A subagent session that is not folded says which session it ran under.

## Why did this session cost this

```
codeburn sessions --id <id> --why
codeburn sessions --id <id> --why --format json
```

Explains why one Claude Code session cost what it did. It reads Claude Code main sessions only, not subagent sessions or other tools. On the command line, --id can be the start of a session id, and the newest matching session is used. In the desktop app (and the VS Code dashboard) the same view opens when you click a Claude Code session in Sessions.

## Headline and verdict

- Cost: what this session cost, plus what its helpers cost, for example "+$1.80 in 3 helpers". A helper is a subagent the session launched.
- KPIs: prompts, calls, wall clock time, and how many findings are worth a look. A prompt is a message sent to the agent, typed or injected.
- Verdict: one line from the top finding, such as "Prompt 4 alone cost $3.10, 41% of the session.", "Helpers launched by prompt 2 cost ...", or "Re-reading the growing context cost ...". With no finding it says "Nothing stood out". Failed steps are added at the end.

When the Sessions list shows a different amount for the row, a note says so. This view prices every call in the transcript, including calls a forked or resumed session shares with another row.
