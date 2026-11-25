---
title: "3commas-api mcp--tools--create_api_profile"
category: general
audience: agent
tags: ["3commas-api"]
source_url: https://trade.3commas.io/docs/mcp/tools/create_api_profile
last_reviewed: 2026-11-25
verified_against: "trade.3commas.io/docs snapshot 2026-11-25"
task: "Use 3commas-api mcp--tools--create_api_profile."
relates_to:
---

# 3commas-api mcp--tools--create_api_profile

> Source: https://trade.3commas.io/docs/mcp/tools/create_api_profile · Verified against: trade.3commas.io/docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use 3commas-api mcp--tools--create_api_profile.

### Description

Based on: /docs/rest-api/post-api-profile-create

Create Exchange API Profile for 3Commas.

Use to ask about:

* connect a new exchange account
* create a new API profile
* add exchange API credentials
* connect Binance, Bybit, OKX or another supported exchange
* create a trading account connection in 3Commas

Prompt example

Create Profile Api for binance with api key my\_api\_343deff3fse and secret my\_secret\_dfs23refcsdss,
name: My-Binance-Api

Prompt example

Create Profile Api for binance with api key my\_api\_343deff3fse and secret my\_secret\_dfs23refcsdss,
name: My-Binance-Api, margin mode: isolated.

### Input Schema

The Input Schema Provided to LLM.

Required: api, name, exchangeFamily

## 3commas-api mcp--tools--create_api_profile (continued 1)

```
{
  "inputSchema": {
    "type": "object",
    "properties": {
      "api": {
        "type": "string",
        "minLength": 2,
        "maxLength": 896,
        "description": "Exchange API key. Sensitive credential; never disclose in responses. Omit when paperTrading is true. Required when paperTrading is false."
      },
      "secret": {
        "type": [
          "string",
          "null"
        ],
        "minLength": 2,
        "maxLength": 2048,
        "description": "Optional exchange API secret key. Required by exchanges that use an API secret. Sensitive credential. Omit when paperTrading is true."
      },
      "name": {
        "type": "string",
        "minLength": 2,
        "maxLength": 255,
        "pattern": "^[a-zA-Z0-9_.-]+$",
        "description": "API profile name. Allowed characters: letters, numbers, underscore, dot and hyphen."
      },
      "exchangeFamily": {
        "type": "string",
        "minLength": 1,
        "maxLength": 255,
        "description": "Exchange family code returned by get_exchange_families."
      },
      "marginMode": {
        "type": "string",
        "enum": [
          "cross",
          "isolated"
        ],
        "default": "cross",
        "description": "Margin mode."
      },
      "tradeMode": {
        "type": "string",
        "enum": [
          "auto",
          "one_way_mode",
          "hedge_mode"
        ],
        "default": "one_way_mode",
        "description": "Exchange trading position mode."
      },
      "password": {
        "type": [
          "string",
          "null"
        ],
        "minLength": 2,
        "maxLength": 2048,
        "description": "Optional exchange API password or passphrase. Sensitive credential."
      },
      "applicationId": {
        "type": [
          "string",
          "null"
        ],
        "minLength": 1,
        "maxLength": 2048,
        "description": "Optional exchange application ID."
      },
      "paperTrading": {
        "type": "boolean",
        "default": false,
        "description": "Create a demo API profile for paper trading rather than real trading. When true, api and secret are not required. When false, api is required."
      }
    }
  }
}
```

## 3commas-api mcp--tools--create_api_profile (continued 2)

*We are continuously improving the platform, and new endpoints and features will be added soon to make your automated trading more flexible and efficient.*

* Description
* Input Schema
