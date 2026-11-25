---
title: "3commas-api mcp--tools--switch_dca_bot_pause"
category: general
audience: agent
tags: ["3commas-api"]
source_url: https://trade.3commas.io/docs/mcp/tools/switch_dca_bot_pause
last_reviewed: 2026-11-25
verified_against: "trade.3commas.io/docs snapshot 2026-11-25"
task: "Use 3commas-api mcp--tools--switch_dca_bot_pause."
relates_to:
---

# 3commas-api mcp--tools--switch_dca_bot_pause

> Source: https://trade.3commas.io/docs/mcp/tools/switch_dca_bot_pause · Verified against: trade.3commas.io/docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use 3commas-api mcp--tools--switch_dca_bot_pause.

### Description

Based on: /docs/rest-api/switch-pause-of-dca-bot

This action toggles state. For an active bot, send stopCondition: "stop_only" to keep positions open, or "stop_and_close_all" to request closing them. For a fully paused bot, omit stopCondition to restart trading. The paused_with_unrealized state cannot use this action. Check status first so a repeated call does not reverse the result. No 2FA code is needed, even when Trading 2FA is on.

Required permission: dca_bot:write.

Prompt example

Pause DCA Bot bot-code and keep its open positions.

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
        "stop_and_close_all"
      ],
      "description": "Required to pause an active bot. stop_only leaves positions open; stop_and_close_all requests closing them. Omit to resume a paused bot."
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
