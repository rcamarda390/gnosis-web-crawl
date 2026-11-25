---
title: "3commas-api mcp--tools--stop_grid_bot"
category: general
audience: agent
tags: ["3commas-api"]
source_url: https://trade.3commas.io/docs/mcp/tools/stop_grid_bot
last_reviewed: 2026-11-25
verified_against: "trade.3commas.io/docs snapshot 2026-11-25"
task: "Use 3commas-api mcp--tools--stop_grid_bot."
relates_to:
---

# 3commas-api mcp--tools--stop_grid_bot

> Source: https://trade.3commas.io/docs/mcp/tools/stop_grid_bot · Verified against: trade.3commas.io/docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use 3commas-api mcp--tools--stop_grid_bot.

### Description

Based on: /docs/rest-api/stop-grid-bot

Set stopCondition to stop_only to leave positions open, stop_and_close_all to request closing them, or stop_and_close_all_and_convert_to_profit_currency to also convert proceeds (spot only). For webhook bots, awaitStartSignal: true allows another start alert; the cabinet form defaults to true, while this API defaults to false. No 2FA code is needed, even when Trading 2FA is on. Position closing is asynchronous.

Required permission: grid_bot:write.

Prompt example

Stop Grid Bot bot-code and close its positions.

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
    "stopCondition": {
      "type": "string",
      "enum": [
        "stop_only",
        "stop_and_close_all",
        "stop_and_close_all_and_convert_to_profit_currency"
      ],
      "description": "Stop only keeps positions; stop and close requests closing; close and convert also converts proceeds to the configured profit currency and is spot only."
    },
    "awaitStartSignal": {
      "type": "boolean",
      "description": "For webhook alert bots: true allows a future start alert after stopping. The cabinet form defaults to true; this API defaults to false if omitted."
    }
  },
  "required": [
    "code",
    "stopCondition"
  ],
  "additionalProperties": false
}
```

* Description
* Input Schema
