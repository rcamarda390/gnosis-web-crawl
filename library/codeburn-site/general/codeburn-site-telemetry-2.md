---
title: "Telemetry & Privacy: Inside the once-daily usage snapshot"
category: general
audience: agent
tags: ["codeburn-site"]
source_url: https://codeburn.app/telemetry
last_reviewed: 2026-11-25
verified_against: "codeburn.app non-docs snapshot 2026-10-12"
task: "Use Telemetry & Privacy: Inside the once-daily usage snapshot."
relates_to:
  - by-subject/codeburn-site/general/codeburn-site-telemetry.md
---

# Telemetry & Privacy

> Source: https://codeburn.app/telemetry · Verified against: codeburn.app non-docs snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Telemetry & Privacy: Inside the once-daily usage snapshot.

## Inside the once-daily usage snapshot

This is the richest event, so it gets its own breakdown. It is an aggregate, capped at one per calendar day, taken from your standard all-providers view so the buckets stay stable:

- Period label

The date range the snapshot summarizes, such as "Last 30 days".

- Provider count

How many providers were detected. A count, not their names.

- Total cost bucket

Your total spend mapped to one coarse range, never a number.

- Top model names (up to 8)

The names of your most-used models, each paired with a coarse cost bucket and, when it can be determined, the single task category that model is used for most (for example "coding" or "debugging"). Names, buckets, and one category label per model only — never a dollar figure.

- Task categories (up to 12)

The mix of task categories you work in — coding, debugging, refactoring, and so on — each with its one-shot rate: the share of tasks resolved on the first attempt, rounded to two decimals (or marked unavailable). Category names and rates only.

- MCP servers used (up to 12)

The names of the MCP servers you have configured and use, each with a coarse usage bucket. Server names are configuration identifiers, like model names — never their arguments, paths, or results.

- Skills used (up to 12)

The names of the skills you invoke, each with a coarse usage bucket. Skill names only, never their inputs, prompts, or output.

Cost is never a raw number. It is placed into one of these coarse buckets (in US dollars):

<11-1010-5050-200200-1k1k+

Usage counts — how often each MCP server or skill was used — are coarsened the same way, never an exact tally:

1-1010-100100-1k1k+

## What is never collected

None of the following ever leaves your machine through telemetry:

- ✕Your prompts or conversations
- ✕Your code, diffs, or file contents
- ✕File paths, folder names, or project names
- ✕Raw dollar amounts (spend is always bucketed into coarse ranges)
- ✕API keys, tokens, or credentials
- ✕Your name, email, IP address, or anything else that identifies you

The receiving server is built to match: it validates each batch, discards anything unexpected, and never records your IP address or user agent.

## Turning it off

The toggle lives in Settings › Privacy. Turning it off stops everything at once: any queued events are dropped, nothing further is sent, and your install ID is rotated. You can turn it back on from the same place whenever you like.
