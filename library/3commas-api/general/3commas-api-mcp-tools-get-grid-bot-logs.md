---
title: "3commas-api mcp--tools--get_grid_bot_logs"
category: general
audience: agent
tags: ["3commas-api"]
source_url: https://trade.3commas.io/docs/mcp/tools/get_grid_bot_logs
last_reviewed: 2026-11-25
verified_against: "trade.3commas.io/docs snapshot 2026-11-25"
task: "Use 3commas-api mcp--tools--get_grid_bot_logs."
relates_to:
---

# 3commas-api mcp--tools--get_grid_bot_logs

> Source: https://trade.3commas.io/docs/mcp/tools/get_grid_bot_logs · Verified against: trade.3commas.io/docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use 3commas-api mcp--tools--get_grid_bot_logs.

### Description

List Grid Bot webhook alert logs from the last three days, newest first. This action is available only for webhook Grid Bots. Opening logs marks the bot’s log notification as seen, as in the cabinet.

Required permission: grid_bot:read.

Prompt example

Show recent webhook logs of Grid Bot bot-code.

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
