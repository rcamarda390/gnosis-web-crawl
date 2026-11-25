---
title: "3commas-api mcp--tools--get_dca_bot"
category: general
audience: agent
tags: ["3commas-api"]
source_url: https://trade.3commas.io/docs/mcp/tools/get_dca_bot
last_reviewed: 2026-11-25
verified_against: "trade.3commas.io/docs snapshot 2026-11-25"
task: "Use 3commas-api mcp--tools--get_dca_bot."
relates_to:
---

# 3commas-api mcp--tools--get_dca_bot

> Source: https://trade.3commas.io/docs/mcp/tools/get_dca_bot · Verified against: trade.3commas.io/docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use 3commas-api mcp--tools--get_dca_bot.

### Description

Based on: /docs/rest-api/get-dca-bot

Get a DCA Bot by its code. This tool returns cabinet grid data, not a complete editable settings payload. This tool runs on 3Commas.

Required permission: dca_bot:read.

Prompt example

Show the DCA Bot with code bot-code.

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
