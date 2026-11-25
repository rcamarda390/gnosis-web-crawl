---
title: "CodeBurn in your agent (MCP)"
category: docs
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/docs/mcp.md
last_reviewed: 2026-11-25
verified_against: "codeburn@29c1de8 (2026-11-23)"
task: "Use CodeBurn in your agent (MCP)."
relates_to:
---

# CodeBurn in your agent (MCP)

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/docs/mcp.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use CodeBurn in your agent (MCP).

```bash
claude mcp add codeburn -- npx -y codeburn mcp
```

codeburn mcp runs a local MCP server over stdio, so Claude Code, Cursor, or any MCP client can ask "where did my tokens go this week?" or "how do I spend less?" mid-conversation. It exposes two tools:

| Tool | What it returns |
|------|-----------------|
| get_usage | Spend and usage with breakdowns by tool, model, project, and task (fast) |
| get_savings | Cost reductions: waste findings, retry tax, routing waste (slower, deeper analysis) |

Everything is read from local disk, same as the CLI. Project names are pseudonymized by default; the agent only sees real names if it asks with include_project_names: true. For other MCP clients, configure a stdio server with command npx and args -y codeburn mcp.

get_usage totals include costBasis when there is spend: the share of cost, from 0 to 1, that is recorded by the tool itself, calculated from measured tokens at published prices, or estimated from content length. The other two bases, included (a subscription already paid) and unpriced (no known price), are $0 and carry no share. New keys can appear in the output, so read fields by name.
