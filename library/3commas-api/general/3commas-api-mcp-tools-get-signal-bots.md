---
title: "3commas-api mcp--tools--get_signal_bots"
category: general
audience: agent
tags: ["3commas-api"]
source_url: https://trade.3commas.io/docs/mcp/tools/get_signal_bots
last_reviewed: 2026-11-25
verified_against: "trade.3commas.io/docs snapshot 2026-11-25"
task: "Use 3commas-api mcp--tools--get_signal_bots."
relates_to:
---

# 3commas-api mcp--tools--get_signal_bots

> Source: https://trade.3commas.io/docs/mcp/tools/get_signal_bots · Verified against: trade.3commas.io/docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use 3commas-api mcp--tools--get_signal_bots.

### Description

Based on: /docs/rest-api/get-signal-bots

List your Signal Bots. Results are paginated; use the returned bot code for other tools. This tool runs on 3Commas.

Required permission: signal_bot:read.

Prompt example

List my Signal Bots.

### Input Schema

```
{
  "type": "object",
  "properties": {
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
  "additionalProperties": false
}
```

* Description
* Input Schema
