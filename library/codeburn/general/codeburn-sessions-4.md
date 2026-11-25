---
title: "Sessions & Pull Requests: Pull requests"
category: general
audience: agent
tags: ["codeburn"]
source_url: https://codeburn.app/docs/sessions
last_reviewed: 2026-11-25
verified_against: "codeburn.app/docs snapshot 2026-10-12"
task: "Use Sessions & Pull Requests: Pull requests."
relates_to:
  - by-subject/codeburn/general/codeburn-sessions.md
  - by-subject/codeburn/general/codeburn-sessions-3.md
  - by-subject/codeburn/general/codeburn-sessions-5.md
---

# Sessions & Pull Requests

> Source: https://codeburn.app/docs/sessions · Verified against: codeburn.app/docs snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Sessions & Pull Requests: Pull requests.

## Pull requests

```
codeburn sessions --by-pr
codeburn sessions --by-pr --format json
```

Spend is attributed to pull requests turn by turn, so every row adds up without double counting. A subagent run is included in the PR where its work happened: a run that pushes a branch is charged to that branch's PR, and a subagent whose description names exactly one PR folds into that PR. Totals do not change, only which PR holds the money.

## On the command line

--by-pr prints one row per PR: PR, Cost, Saved, Runs, Calls, Models, First and Last. The footer reconciles the total: what the rows add up to, across how many runs, and how much spend was not tied to a specific PR. A run is a PR-linked session or a folded subagent run.

--format json returns { prs, distinct }. Each PR row carries every field the desktop uses, including state, openedAt, mergedAt, timeToMergeMs, oneShot, followUpRounds, followUpAt, reviewRuns, costSplit, carriedUSD, linkEvidence, runList and categories. The status, timeline, runs and cost by phase are drawn only in the desktop app.

## In the desktop app

The Pull requests section starts with a summary: Attributed spend, Pull requests, Linked sessions and Folded agent runs. Below it, one card per PR, sorted by spend, highest first.

- Status: Merged with its date, Closed, Open, or Open · draft. A plain open shows no status, because a merge done outside the session would not be seen.
- Spend: the PR's cost. ~ means approximate: the transcript expired before per-turn capture, so the PR got an even share of the whole session.
- Models: every model that worked on the PR, by cost.
- One shot or N follow-up rounds. One shot means the PR was opened in a session with a known branch and nothing was pushed to it afterwards. A follow-up round is a group of pushes to the PR's branch after it was opened: a push more than 10 minutes after the previous one starts a new round. When the open was not seen, the card says "Your follow-ups: N", or "Follow-ups: not tracked".
- Review runs: a review run is an agent run that read the PR (with gh pr view, diff, checkout or review, or git diff when its description names the PR) and made no commit or push, or a turn that ran gh pr review. The card says "Reviewed by you ($X)", "Reviewed by Opus 5.5 run ($X)", "2 review runs ($X)" or "No review run found".
- From other work in the same session: Claude Code links a whole session to its latest PR. Carried spend is spend from work in that session that never named this PR or pushed its branch. The card shows it when it is at least $0.50 and at least 20% of the PR's cost.
- Linked by pr-link only: only Claude Code's own pr-link entries tie this spend to the PR. No command or prompt named it.

Click a card to open its details:

## In the desktop app (cont. 1)

- Timeline: Opened, First review, each Follow-up round and Merged, with the time to merge ("2h 10m after open").
- Runs: the main session and each agent run behind the PR, with why it counts (named this PR, pushed this PR's branch, ran gh on this PR, opened it, or other work in this session), its top model and cost.
- Cost by phase: Building, Review runs, and After first review. The three add up to the PR's cost.
- Work breakdown: cost per task category, the top five plus Other.
- View sessions for this pull request: opens Sessions filtered to the sessions behind the PR.
