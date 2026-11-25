---
title: "3commas-api mcp--tools--get_signal_bot_alerts"
category: general
audience: agent
tags: ["3commas-api"]
source_url: https://trade.3commas.io/docs/mcp/tools/get_signal_bot_alerts
last_reviewed: 2026-11-25
verified_against: "trade.3commas.io/docs snapshot 2026-11-25"
task: "Use 3commas-api mcp--tools--get_signal_bot_alerts."
relates_to:
---

# 3commas-api mcp--tools--get_signal_bot_alerts

> Source: https://trade.3commas.io/docs/mcp/tools/get_signal_bot_alerts · Verified against: trade.3commas.io/docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use 3commas-api mcp--tools--get_signal_bot_alerts.

### Description

Based on: /docs/rest-api/get-signal-bot-alerts

Returns this bot's external webhook URL, action codes, and JSON examples matching the cabinet Alerts panel. For message, POST an action code as text/plain. For base_json or advanced_json, POST an example JSON body as application/json, choosing the code for the action you want. For trading_view_strategy, use strategyTemplate with TradingView placeholders. The tool only reads templates; it does not send the signal. A webhook response acknowledges receipt, not an exchange fill; check bot logs and positions.

Required permission: signal_bot:read.

Prompt example

Show the webhook URL and entry alert for Signal Bot bot-code.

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
