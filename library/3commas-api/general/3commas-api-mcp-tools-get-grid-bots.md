---
title: "3commas-api mcp--tools--get_grid_bots"
category: general
audience: agent
tags: ["3commas-api"]
source_url: https://trade.3commas.io/docs/mcp/tools/get_grid_bots
last_reviewed: 2026-11-25
verified_against: "trade.3commas.io/docs snapshot 2026-11-25"
task: "Use 3commas-api mcp--tools--get_grid_bots."
relates_to:
---

# 3commas-api mcp--tools--get_grid_bots

> Source: https://trade.3commas.io/docs/mcp/tools/get_grid_bots · Verified against: trade.3commas.io/docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use 3commas-api mcp--tools--get_grid_bots.

### Description

Based on: /docs/rest-api/get-grid-bots

List your Grid Bots. Results are paginated; use the returned bot code for other tools. This tool runs on 3Commas.

Required permission: grid_bot:read.

Prompt example

List my Grid Bots.

### Input Schema

```
{
  "type": "object",
  "properties": {
    "page": {
      "type": "integer",
      "minimum": 1,
      "description": "Page number."
    },
    "limit": {
      "type": "integer",
      "minimum": 1,
      "maximum": 100,
      "description": "Number of results per page."
    }
  },
  "additionalProperties": false
}
```

* Description
* Input Schema
