---
title: "3commas-api mcp--tools--close_all_dca_bot_positions"
category: general
audience: agent
tags: ["3commas-api"]
source_url: https://trade.3commas.io/docs/mcp/tools/close_all_dca_bot_positions
last_reviewed: 2026-11-25
verified_against: "trade.3commas.io/docs snapshot 2026-11-25"
task: "Use 3commas-api mcp--tools--close_all_dca_bot_positions."
relates_to:
---

# 3commas-api mcp--tools--close_all_dca_bot_positions

> Source: https://trade.3commas.io/docs/mcp/tools/close_all_dca_bot_positions · Verified against: trade.3commas.io/docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use 3commas-api mcp--tools--close_all_dca_bot_positions.

### Description

Request closing all open DCA Bot positions while leaving the bot in its current state. It can open new positions later. The response confirms the request, not exchange fills.

Required permission: dca_bot:write.

Prompt example

Close all positions of DCA Bot bot-code.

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
