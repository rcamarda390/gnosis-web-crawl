---
title: "3commas-api mcp--tools--get_grid_bot_positions_history"
category: general
audience: agent
tags: ["3commas-api"]
source_url: https://trade.3commas.io/docs/mcp/tools/get_grid_bot_positions_history
last_reviewed: 2026-11-25
verified_against: "trade.3commas.io/docs snapshot 2026-11-25"
task: "Use 3commas-api mcp--tools--get_grid_bot_positions_history."
relates_to:
---

# 3commas-api mcp--tools--get_grid_bot_positions_history

> Source: https://trade.3commas.io/docs/mcp/tools/get_grid_bot_positions_history · Verified against: trade.3commas.io/docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use 3commas-api mcp--tools--get_grid_bot_positions_history.

### Description

List historical Grid Bot position summaries, newest first. Use page and limit to navigate.

Required permission: grid_bot:read.

Prompt example

Show recent closed positions of Grid Bot bot-code.

### Input Schema

```
{
  "type": "object",
  "properties": {
    "code": {
      "type": "string",
      "minLength": 1,
      "description": "Code that identifies the bot, available in bot list results."
    },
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
  "required": [
    "code"
  ],
  "additionalProperties": false
}
```

* Description
* Input Schema
