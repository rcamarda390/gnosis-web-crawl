---
title: "Export: JSON"
category: docs
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/docs/export.md
last_reviewed: 2026-11-25
verified_against: "codeburn@29c1de8 (2026-11-23)"
task: "Use Export: JSON."
relates_to:
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-export.md
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-export-3.md
---

# Export

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/docs/export.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use Export: JSON.

## JSON

The top-level keys, in this order:

| Key | Type | Meaning |
|---|---|---|
| schema | string | The format version. Currently codeburn.export.v3 |
| generated | string | When the file was written, ISO 8601, UTC |
| currency | object | code (for example USD), rate (number, units of code per 1 USD) and symbol |
| summary | list | One row per period |
| periods | list | One object per period: label, daily, activity, models |
| projects | list | One row per project |
| sessions | list | One row per session |
| records | list | One row per served API call |
| tools | list | Tool calls |
| mcp | list | MCP server calls |
| shellCommands | list | Shell commands run by the agent |

Units used in every table below:

- Tokens are integers.
- Money is a number in the currency in currency.code. There is no unit in the key. Money in every section except records is rounded to the currency's usual decimals (2 for USD, 0 for JPY). Money in records is not rounded.
- share is a percent from 0 to 100, with 2 decimals.
- costBasis in a record is a text value. In daily and sessions it is an object that gives the share of cost, as a fraction from 0 to 1, for each of recorded, calculated and estimated. A share of zero is left out.
- A cell with no value is an empty string "" where the table says so. Fields marked optional are left out of the object when they have no value.

## summary

| Field | Type | Meaning |
|---|---|---|
| period | string | Period label |
| cost | number | Cost |
| saved | number | What local calls would have cost at a paid model's price. Their cost is 0 |
| apiCalls | number | Number of API calls |
| sessions | number | Number of sessions |
| projects | number | Number of projects with cost or savings |

## periods[].daily

One row per local day with usage.

| Field | Type | Meaning |
|---|---|---|
| period | string | Period label |
| date | string | Local calendar day, YYYY-MM-DD |
| cost | number | Cost |
| saved | number | Savings |
| apiCalls | number | API calls |
| sessions | number | Sessions with a call that day |
| inputTokens | number | Input tokens |
| outputTokens | number | Output tokens |
| cacheReadTokens | number | Tokens read from the cache |
| cacheWriteTokens | number | Tokens written to the cache |
| costBasis | object | Share of cost by basis. Optional |

## periods[].activity

Spend by kind of work, biggest first.

| Field | Type | Meaning |
|---|---|---|
| period | string | Period label |
| activity | string | Category name. One of Coding, Debugging, Feature Dev, Refactoring, Testing, Exploration, Planning, Delegation, Git Ops, Build/Deploy, Conversation, Brainstorming, General |
| cost | number | Cost |
| share | number | Percent of the period's cost |
| turns | number | Number of turns |

## periods[].models

Spend by model, biggest first. The model name here is the short display name, for example Sonnet 4.5. Records and sessions use the raw model id.

| Field | Type | Meaning |
|---|---|---|
| period | string | Period label |
| model | string | Model display name |
| cost | number | Cost |
| saved | number | Savings |
| share | number | Percent of the period's cost |
| apiCalls | number | API calls |
| editTurns | number | Turns that edited files |
| oneShotRate | number or "" | Percent of edit turns done without a retry. Empty when there are no edit turns |
| retriesPerEdit | number or "" | Average retries per edit turn. Empty when there are no edit turns |
| costPerEdit | number or "" | Cost per edit turn. Empty when there are no edit turns |
| inputTokens | number | Input tokens |
| outputTokens | number | Output tokens |
| cacheReadTokens | number | Cache read tokens |
| cacheWriteTokens | number | Cache write tokens |

## projects

Biggest first.

| Field | Type | Meaning |
|---|---|---|
| project | string | Project folder, as CodeBurn names it |
| cost | number | Cost |
| saved | number | Savings |
| avgPerSession | number or "" | Cost divided by sessions |
| share | number | Percent of the cost of all projects |
| apiCalls | number | API calls |
| sessions | number | Sessions |
