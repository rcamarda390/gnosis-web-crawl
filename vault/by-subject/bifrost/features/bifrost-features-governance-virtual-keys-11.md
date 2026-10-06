---
title: "Virtual Keys: Error Responses"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/governance/virtual-keys.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Virtual Keys: Error Responses."
relates_to: ["bifrost-features-governance-virtual-keys", "bifrost-features-governance-virtual-keys-10"]
---

# Virtual Keys

> Source: https://docs.getbifrost.ai/features/governance/virtual-keys.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Virtual Keys: Error Responses.

## Error Responses

`type` is a **top-level** field, beside `status_code`, and `error` carries only the
message. A client branching on the refusal reads `type`, not `error.type`.

* Authentication Required (401), when no credential was presented and virtual keys are mandatory

```json theme={null}
{
  "type": "virtual_key_required",
  "status_code": 401,
  "error": {
    "message": "virtual key is required. Provide a virtual key via the x-bf-vk header."
  }
}
```

* Inactive or Expired (403), when the credential is real but may not be used

```json theme={null}
{
  "type": "access_blocked",
  "status_code": 403,
  "error": {
    "message": "virtual key is inactive"
  }
}
```

A key that is both inactive and expired reports `is inactive`: the check runs in that
order and answers on the first that matches. The same type and shape covers an expired
key (`virtual key has expired`) and an access profile that is inactive or expired.

* Rate Limit Exceeded (429): `rate_limited`, or `token_limited` / `request_limited` for the dimension that ran out

```json theme={null}
{
  "type": "token_limited",
  "status_code": 429,
  "error": {
    "message": "Rate limit exceeded: rate limit violated for vk_model_config * : [token limit exceeded (1500/1000, resets every 1h)]"
  }
}
```

* Budget Exceeded (402)

```json theme={null}
{
  "type": "budget_exceeded",
  "status_code": 402,
  "error": {
    "message": "Budget exceeded: vk_model_config * budget exceeded: 105.5000 >= 100.0000 dollars"
  }
}
```

The name after the holder kind is what ran out, so a refusal says which tier stopped the
request rather than only that something did.

* Model Not Allowed (403)

```json theme={null}
{
  "type": "model_blocked",
  "status_code": 403,
  "error": {
    "message": "Model 'gpt-4o' is not allowed for virtual key 'my-key'"
  }
}
```

* Provider Not Allowed (403)

## Error Responses (cont. 1)

```json theme={null}
{
  "type": "provider_blocked",
  "status_code": 403,
  "error": {
    "message": "Provider 'anthropic' is not allowed for virtual key 'my-key'"
  }
}
```

* MCP Tool Not Allowed (403)

```json theme={null}
{
  "type": "mcp_tool_blocked",
  "status_code": 403,
  "error": {
    "message": "MCP tool 'filesystem-write_file' is not allowed for virtual key 'my-key'"
  }
}
```

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
