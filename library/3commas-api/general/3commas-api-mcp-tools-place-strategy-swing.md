---
title: "3commas-api mcp--tools--place_strategy_swing"
category: general
audience: agent
tags: ["3commas-api"]
source_url: https://trade.3commas.io/docs/mcp/tools/place_strategy_swing
last_reviewed: 2026-11-25
verified_against: "trade.3commas.io/docs snapshot 2026-11-25"
task: "Use 3commas-api mcp--tools--place_strategy_swing."
relates_to:
---

# 3commas-api mcp--tools--place_strategy_swing

> Source: https://trade.3commas.io/docs/mcp/tools/place_strategy_swing · Verified against: trade.3commas.io/docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use 3commas-api mcp--tools--place_strategy_swing.

### Description

Based on: /docs/rest-api/post-strategies-id-swing

Enable swing mode for an active trading strategy on 3Commas.

Opens opposite strategy.
Action can be applied only to entered FUTURE/SWAP strategies with no DCA settings.

Use to ask about:

* swing strategy id123456
* opens opposite strategy id123456

Prompt example

Swing id123456 strategy with client id mega-omega~client-id-1773735061000-2

### Input Schema

The Input Schema Provided to LLM.

Required: id

```
{
  "inputSchema": {
    "type": "object",
    "properties": {
      "id": {
        "type": "string",
        "minLength": 4,
        "maxLength": 255,
        "description": "Strategy ID or clientId"
      },
      "clientId": {
        "type": "string",
        "minLength": 32,
        "maxLength": 64,
        "pattern": "^[~=a-zA-Z0-9-]+$",
        "description": "Optional user-provided unique identifier for the new strategy. Allowed characters: letters (A-Z, a-z), digits (0-9), hyphen (-), tilde (~), and equals sign (=). Example: mega-omega~client-id-1773735061000-2."
      }
    },
    "required": [
      "id"
    ],
    "additionalProperties": false
  }
}
```

*We are continuously improving the platform, and new endpoints and features will be added soon to make your automated trading more flexible and efficient.*

* Description
* Input Schema
