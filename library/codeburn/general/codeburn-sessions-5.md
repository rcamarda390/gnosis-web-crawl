---
title: "Sessions & Pull Requests: How pull requests are detected"
category: general
audience: agent
tags: ["codeburn"]
source_url: https://codeburn.app/docs/sessions
last_reviewed: 2026-11-25
verified_against: "codeburn.app/docs snapshot 2026-10-12"
task: "Use Sessions & Pull Requests: How pull requests are detected."
relates_to:
  - by-subject/codeburn/general/codeburn-sessions.md
  - by-subject/codeburn/general/codeburn-sessions-4.md
---

# Sessions & Pull Requests

> Source: https://codeburn.app/docs/sessions · Verified against: codeburn.app/docs snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Sessions & Pull Requests: How pull requests are detected.

## How pull requests are detected

Everything comes from session data already on your disk. CodeBurn never calls GitHub.

- A session is linked to a PR by a GitHub pull request URL: Claude Code's pr-link entries, or a github.com/.../pull/N link in a prompt. Hermes and ZCode sessions are linked by the PR URLs they contain.
- Opens, pushes, merges and reviews are read from the commands the agent ran: gh pr create, git push, gh pr merge, close, ready, reopen and review.
- Only the command is stored, not its result, so a failed push or merge still counts.
- What you do outside the agent is not seen: a merge on the GitHub website, a push from your own terminal, or a review someone else posts. A merge run through a script or a shell variable is not seen either.
- A bare git push in a main session never counts as a follow-up, and a branch used by two PRs maps to neither. A subagent description names a PR with PR 22 or a PR URL. A bare #22 is not enough.
- PR links are captured as transcripts are parsed, so older sessions only gain them on their next re-parse.

## By work unit

--by-work-unit folds each session that carries provider-recorded lineage under the orchestration root it names: one row per unit with the root's title and project, cost and calls summed over root plus children, and the children listed indented beneath. The table adds a Children column. The evidence has to come from the provider, so a session with no recorded parent stays a standalone row, and anything ambiguous, such as a parent outside the period, is left ungrouped rather than guessed. With --format json the flag emits a { sessions, workUnits } envelope, where sessions is the usual row array.

## Contributions

```
codeburn sessions --format json --contributions
```

Adds a contributions.segments array to each row. Segments split the session's spend by day, task category, git branch and pull request set, with cost, calls, tokens and a per-model cost map. They add up to the row's cost. This is what the desktop app uses to show what a session contributed to a selection.

## audit

```
codeburn audit                   # last 30 days
codeburn audit -p week
codeburn audit --provider codex
codeburn audit --format json
```

Audit answers "where does this number come from?". It buckets every call by provider and model, and shows the raw token fields the provider recorded next to the totals CodeBurn actually displays and prices: reasoning tokens folded into output, and the two cache-read vocabularies (Anthropic and OpenAI) collapsed into one. Columns are Provider, Model, Calls, Input, Output, Reason, Cache wr, Cache rd, and Cost. It accepts the same --from, --to, --route, --billing, --project and --exclude filters as sessions.

It also recomputes cost per component from the rates it used, so a gap between the recomputed total and the attributed cost points at a pricing detail (a fast-mode multiplier, a 1-hour cache rate) rather than a parsing bug. Models with no pricing entry show no rates, which is the usual cause of a $0.00 row.

## overview

```
codeburn overview                # this month, plain text
codeburn overview -p week
codeburn overview --no-color
```

A copy-pasteable plain-text summary of a period, defaulting to the current month. Accepts the usual --from, --to, --provider, --project, and --exclude filters, and includes your configured [budget](by-subject/codeburn/general/codeburn-budget.md) when no filters are narrowing the numbers.
