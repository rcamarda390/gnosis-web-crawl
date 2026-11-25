---
title: "3commas-api mcp--tools--restart_grid_bot"
category: general
audience: agent
tags: ["3commas-api"]
source_url: https://trade.3commas.io/docs/mcp/tools/restart_grid_bot
last_reviewed: 2026-11-25
verified_against: "trade.3commas.io/docs snapshot 2026-11-25"
task: "Use 3commas-api mcp--tools--restart_grid_bot."
relates_to:
---

# 3commas-api mcp--tools--restart_grid_bot

> Source: https://trade.3commas.io/docs/mcp/tools/restart_grid_bot · Verified against: trade.3commas.io/docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use 3commas-api mcp--tools--restart_grid_bot.

### Description

Based on: /docs/rest-api/restart-grid-bot

Restart a fully stopped Grid Bot. Grid Bot AI bots do not offer this action. A blocking API error must be fixed first. Restart can resume automated trading and open positions. No 2FA code is needed, even when Trading 2FA is on.

Required permission: grid_bot:write.

Prompt example

Restart my stopped Grid Bot bot-code.

### Input Schema

```
{
  "type": "object",
  "properties": {
    "code": {
      "type": "string",
      "minLength": 1,
      "description": "Code that identifies the bot, available in bot list results."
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
