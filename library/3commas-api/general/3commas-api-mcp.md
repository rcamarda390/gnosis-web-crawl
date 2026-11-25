---
title: "3commas-api mcp"
category: general
audience: agent
tags: ["3commas-api"]
source_url: https://trade.3commas.io/docs/mcp
last_reviewed: 2026-11-25
verified_against: "trade.3commas.io/docs snapshot 2026-11-25"
task: "Use 3commas-api mcp."
relates_to:
---

# 3commas-api mcp

> Source: https://trade.3commas.io/docs/mcp · Verified against: trade.3commas.io/docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use 3commas-api mcp.

3Commas REST API allows you to trade via MCP, here you can learn how to connect most popular MCP tools with 3Commas.

## How to start

* Sign in into your account or register a new one.
* Open 3Commas API page and create a new API key.

HMAC API keys per Account

Right now we allow up to 10 HMAC API keys per account.

HMAC API and Secret keys

You will see API and Secret keys only once after creation.

HMAC API keys expiration

When creating an API key, you can whitelist specific IP addresses to make the key non-expiring.
However, if the API key is created without any whitelisted IPs, it will expire after three months and be automatically deleted.

* Add 3commas block to your mcpServers config:

```
{
  "mcpServers": {
    "3commas": {
      "url": "https://mcp.trade.3commas.io/mcp",
      "headers": {
        "X-API-Key": "Your API key here",
        "X-Secret-Key": "Your Secret key here"
      }
    }
  }
}
```

*We are continuously improving the platform, and new endpoints and features will be added soon to make your automated trading more flexible and efficient.*

* How to start
