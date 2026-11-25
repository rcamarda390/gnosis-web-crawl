---
title: "3commas-api mcp--tools--close_all_signal_bot_positions"
category: general
audience: agent
tags: ["3commas-api"]
source_url: https://trade.3commas.io/docs/mcp/tools/close_all_signal_bot_positions
last_reviewed: 2026-11-25
verified_against: "trade.3commas.io/docs snapshot 2026-11-25"
task: "Use 3commas-api mcp--tools--close_all_signal_bot_positions."
relates_to:
---

# 3commas-api mcp--tools--close_all_signal_bot_positions

> Source: https://trade.3commas.io/docs/mcp/tools/close_all_signal_bot_positions · Verified against: trade.3commas.io/docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use 3commas-api mcp--tools--close_all_signal_bot_positions.

### Description

Request closing every open position of a Signal Bot. The bot stays enabled or paused as it was and may open new positions later. The response confirms the request, not exchange fills. Check positions after calling.

Required permission: signal_bot:write.

Prompt example

Close all open positions of Signal Bot bot-code, then show me what remains.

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
