---
title: "Export: sessions"
category: docs
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/docs/export.md
last_reviewed: 2026-11-25
verified_against: "codeburn@29c1de8 (2026-11-23)"
task: "Use Export: sessions."
relates_to:
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-export.md
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-export-2.md
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-export-4.md
---

# Export

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/docs/export.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use Export: sessions.

## sessions

Biggest first.

| Field | Type | Meaning |
|---|---|---|
| project | string | Project folder |
| sessionId | string | Session id from the tool |
| startedAt | string | Time of the first event, ISO 8601, as the tool wrote it (UTC for Claude Code). "" when unknown |
| cost | number | Cost |
| saved | number | Savings |
| apiCalls | number | API calls |
| turns | number | Number of turns |
| subagentType | string | Subagent type. Optional |
| model | string | Raw model id. Only when the session used exactly one model. Optional |
| costBasis | object | Share of cost by basis. Optional |
| retained | boolean | true when the session was kept from the cache after the tool removed its transcript. Optional |
| identity | string | Organization or account name that was active when the session started. Only once CodeBurn has seen two or more Claude identities. Optional |

## records

The raw ledger: one row per served API call, in the order read. Some rows are accounting-only (see supplementary).

| Field | Type | Meaning |
|---|---|---|
| project | string | Project folder |
| sessionId | string | Session id |
| timestamp | string | Time of the call, ISO 8601, as the tool wrote it (UTC for Claude Code). Optional |
| category | string | Turn category as a lowercase id: coding, debugging, feature, refactoring, testing, exploration, planning, delegation, git, build/deploy, conversation, brainstorming, general |
| provider | string | Tool id, for example claude, codex, cursor. Run codeburn export --provider x to print the full list |
| subagentType | string | Subagent type. Optional |
| model | string | Raw model id. Optional |
| inputTokens | number | Input tokens |
| outputTokens | number | Output tokens |
| reasoningTokens | number | Reasoning tokens |
| cacheWriteTokens | number | Cache write tokens |
| cacheReadTokens | number | Cache read tokens |
| cost | number | Cost, not rounded |
| savings | number | Savings, not rounded |
| costBasis | string | Where the cost came from: recorded (the tool's own figure), calculated (measured tokens at published prices), estimated (guessed tokens), included (covered by a subscription, $0) or unpriced (no known price, $0). Optional |
| supplementary | boolean | true for an accounting-only row: recovered tokens or cost that is not a separate request. Optional |
| estimated | boolean | true when the cost was priced from estimated or missing token counts. Optional |
| unpriced | boolean | true for a $0 row whose model has no known price. Optional |
| retained | boolean | true when the session was kept after its transcript was removed. Optional |
| listCost | number | Cost at list price, before your price discount. Only when a price discount is set. Optional |
| identity | string | Same as in sessions. Optional |

To count requests, skip rows where supplementary is true.

## tools, mcp, shellCommands

Biggest first. They share one shape, with a different first field.

| Section | First field | Meaning |
|---|---|---|
| tools | tool | Tool name, for example Bash, Edit, Read |
| mcp | server | MCP server name |
| shellCommands | command | The name of each command the agent ran, for example git |

| Field | Type | Meaning |
|---|---|---|
| calls | number | Number of calls |
| share | number | Percent of all calls in this section |
