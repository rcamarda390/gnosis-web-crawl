---
title: "3commas-api mcp--tools--delete_signal_bot"
category: general
audience: agent
tags: ["3commas-api"]
source_url: https://trade.3commas.io/docs/mcp/tools/delete_signal_bot
last_reviewed: 2026-11-25
verified_against: "trade.3commas.io/docs snapshot 2026-11-25"
task: "Use 3commas-api mcp--tools--delete_signal_bot."
relates_to:
---

# 3commas-api mcp--tools--delete_signal_bot

> Source: https://trade.3commas.io/docs/mcp/tools/delete_signal_bot · Verified against: trade.3commas.io/docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use 3commas-api mcp--tools--delete_signal_bot.

### Description

Based on: /docs/rest-api/delete-signal-bot

Delete a stopped Signal Bot by code. Confirm the deletion with the user first. This tool runs on 3Commas.

Required permission: signal_bot:write.

Prompt example

Delete my stopped Signal Bot with code bot-code.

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
