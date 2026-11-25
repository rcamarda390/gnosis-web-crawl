---
title: "3commas-api mcp--tools--get_api_profiles"
category: general
audience: agent
tags: ["3commas-api"]
source_url: https://trade.3commas.io/docs/mcp/tools/get_api_profiles
last_reviewed: 2026-11-25
verified_against: "trade.3commas.io/docs snapshot 2026-11-25"
task: "Use 3commas-api mcp--tools--get_api_profiles."
relates_to:
---

# 3commas-api mcp--tools--get_api_profiles

> Source: https://trade.3commas.io/docs/mcp/tools/get_api_profiles · Verified against: trade.3commas.io/docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use 3commas-api mcp--tools--get_api_profiles.

### Description

Based on: /docs/rest-api/get-api-profiles

Get API profiles with balances (connected exchange accounts) from 3Commas.

Use to ask about:

* API profiles
* balances
* connected exchange accounts
* trading accounts
* account status
* accounts on specific exchanges

Supports filtering by:

* exchanges (exchange codes like BINANCE, OKEX, BYBIT)
* apiProfiles (specific profile IDs)
* statuses (active, no assets, error, disabled)

Prompt example

Show my API profiles.

Prompt example

List active accounts.

Prompt example

Get accounts on Binance.

### Input Schema

The Input Schema Provided to LLM.

## 3commas-api mcp--tools--get_api_profiles (continued 1)

```
{
  "inputSchema": {
    "type": "object",
    "properties": {
      "page": {
        "type": "integer",
        "minimum": 1,
        "description": "Page number (use next_page from previous response)"
      },
      "limit": {
        "type": "integer",
        "minimum": 1,
        "maximum": 100,
        "default": 30,
        "description": "Optional. Number of profiles to return (max 100, default 30)."
      },
      "exchanges": {
        "type": "array",
        "maxItems": 100,
        "uniqueItems": true,
        "items": {
          "type": "string",
          "minLength": 1,
          "maxLength": 255
        },
        "description": "Optional array of exchange codes (e.g. ['BINANCE','BINANCE_FUTURES','BYBIT']). If omitted or empty ([]), all exchanges will be included."
      },
      "apiProfiles": {
        "type": "array",
        "maxItems": 100,
        "uniqueItems": true,
        "items": {
          "type": "string",
          "minLength": 4,
          "maxLength": 255
        },
        "description": "Optional array of API profile IDs / codes (e.g. ['142fs3ddd','2efsdfssdf','3565fdgsfs']). If omitted or empty ([]), all API profiles will be included."
      },
      "statuses": {
        "type": "array",
        "maxItems": 4,
        "uniqueItems": true,
        "items": {
          "type": "string",
          "enum": [
            "active",
            "no_assets",
            "error",
            "disabled"
          ]
        },
        "description": "Optional array of statuses. Example: ['active','error']). If omitted or empty ([]), all statuses will be included."
      }
    },
    "additionalProperties": false
  }
}
```

*We are continuously improving the platform, and new endpoints and features will be added soon to make your automated trading more flexible and efficient.*

* Description
* Input Schema
