---
title: "3commas-api mcp--tools--delete_api_profile"
category: general
audience: agent
tags: ["3commas-api"]
source_url: https://trade.3commas.io/docs/mcp/tools/delete_api_profile
last_reviewed: 2026-11-25
verified_against: "trade.3commas.io/docs snapshot 2026-11-25"
task: "Use 3commas-api mcp--tools--delete_api_profile."
relates_to:
---

# 3commas-api mcp--tools--delete_api_profile

> Source: https://trade.3commas.io/docs/mcp/tools/delete_api_profile · Verified against: trade.3commas.io/docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use 3commas-api mcp--tools--delete_api_profile.

### Description

Based on: /docs/rest-api/post-api-profile-delete

Delete API profile for 3Commas.

Use to ask about:

* delete an API profile
* remove an API profile
* delete a connected exchange account
* remove a connected exchange account
* disconnect an exchange account from 3Commas

Prompt example

Delete the API profile whose masterCode is code\_34j93j0003jkjfwsnaz

### Input Schema

The Input Schema Provided to LLM.

Required: code

```
{
  "inputSchema": {
    "type": "object",
    "properties": {
      "code": {
        "type": "string",
        "minLength": 4,
        "maxLength": 255,
        "description": "Master API profile code (masterCode in get_api_profiles), not the exchange profile code."
      }
    },
    "required": [
      "code"
    ],
    "additionalProperties": false
  }
}
```

*We are continuously improving the platform, and new endpoints and features will be added soon to make your automated trading more flexible and efficient.*

* Description
* Input Schema
