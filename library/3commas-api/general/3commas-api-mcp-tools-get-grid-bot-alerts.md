---
title: "3commas-api mcp--tools--get_grid_bot_alerts"
category: general
audience: agent
tags: ["3commas-api"]
source_url: https://trade.3commas.io/docs/mcp/tools/get_grid_bot_alerts
last_reviewed: 2026-11-25
verified_against: "trade.3commas.io/docs snapshot 2026-11-25"
task: "Use 3commas-api mcp--tools--get_grid_bot_alerts."
relates_to:
---

# 3commas-api mcp--tools--get_grid_bot_alerts

> Source: https://trade.3commas.io/docs/mcp/tools/get_grid_bot_alerts · Verified against: trade.3commas.io/docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use 3commas-api mcp--tools--get_grid_bot_alerts.

### Description

Based on: /docs/rest-api/get-grid-bot-alerts

For a webhook Grid Bot, returns the external webhook URL and startExample and stopExample JSON bodies matching the cabinet Alerts panel. POST the chosen JSON body as application/json to webhookUrl. The tool only reads templates; it does not send the signal. Check bot logs and positions after sending.

Required permission: grid_bot:read.

Prompt example

Show the start and stop webhook messages for Grid Bot bot-code.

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
