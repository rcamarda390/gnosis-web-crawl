---
title: "MCP Server"
category: general
audience: agent
tags: ["codeburn"]
source_url: https://codeburn.app/docs/mcp
last_reviewed: 2026-11-25
verified_against: "codeburn.app/docs snapshot 2026-10-12"
task: "Use MCP Server."
relates_to:
---

# MCP Server

> Source: https://codeburn.app/docs/mcp · Verified against: codeburn.app/docs snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use MCP Server.

Your usage data, available to any MCP client over stdio.

## Register It

In Claude Code:

```
claude mcp add codeburn -- npx -y codeburn mcp
```

Or declare it in a project's .mcp.json, which works for any client that reads that file:

```
{
  "mcpServers": {
    "codeburn": {
      "command": "npx",
      "args": ["-y", "codeburn", "mcp"]
    }
  }
}
```

If CodeBurn is installed globally, command can be codeburn withargs of ["mcp"]. The server speaks JSON-RPC on stdio; runningcodeburn mcp by hand in a terminal is not useful on its own.

## Tools

| Tool | What it returns |
| --- | --- |
| get_usage | Spend and usage for a period, optionally broken down by project, model, task, or provider. Fast. |
| get_savings | Ways to cut cost: optimize findings, retry tax, and routing waste. Slower, deeper analysis. |

### get\_usage parameters

| Parameter | Values |
| --- | --- |
| period | today (default), last_7_days, last_30_days, month_to_date, last_6_months |
| by | project, model, task, provider; omit for a headline summary |
| limit | Rows in the breakdown, 1–100 (default 20) |
| include_project_names | false by default; real project names only when explicitly requested |

### get\_savings parameters

| Parameter | Values |
| --- | --- |
| period | Same set as above (default last_7_days) |
| include_project_names | false by default |

## Read-Only and Local

- Both tools are declared read-only and closed-world: they read local files and never write or call out.
- Project names are pseudonymized unless the caller passes include_project_names: true.
- last_6_months is the widest window available.
- Numbers reflect the most recent scan and can lag the current session by a few minutes.
