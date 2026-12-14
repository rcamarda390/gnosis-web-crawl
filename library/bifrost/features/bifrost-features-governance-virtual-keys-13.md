---
title: "Virtual Keys: Listing models with a virtual key"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/governance/virtual-keys.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Virtual Keys: Listing models with a virtual key."
relates_to:
  - by-subject/bifrost/features/bifrost-features-governance-virtual-keys.md
  - by-subject/bifrost/features/bifrost-features-governance-virtual-keys-12.md
  - by-subject/bifrost/features/bifrost-features-governance-virtual-keys-14.md
---

# Virtual Keys

> Source: https://docs.getbifrost.ai/features/governance/virtual-keys.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Virtual Keys: Listing models with a virtual key.

## Listing models with a virtual key

When you call GET /v1/models with a virtual key, Bifrost only lists (and only queries) providers that are allowed by that virtual key. This avoids unnecessary “provider not allowed” errors in logs and keeps error-rate metrics meaningful. A key with allow_all_providers enabled lists and queries every configured provider.

```bash theme={null}
# Lists models across providers allowed by the virtual key
curl -sS "http://localhost:8080/v1/models" \
  -H "x-bf-vk: <VIRTUAL_KEY>"
```

If you specify a provider explicitly via ?provider=..., that provider must still be allowed by the virtual key or the request will be rejected:

```bash theme={null}
# If "anthropic" is not configured/allowed on this virtual key, this returns 403
curl -sS "http://localhost:8080/v1/models?provider=anthropic" \
  -H "x-bf-vk: <VIRTUAL_KEY>"
```

When disable_auth_on_inference: false (auth enabled):

You must provide both authentication credentials AND the virtual key. Use x-bf-vk for the virtual key since the Authorization header is used for authentication:

```bash theme={null}
curl -X POST http://localhost:8080/v1/chat/completions \
  -H "Authorization: Basic <base64-credentials>" \
  -H "x-bf-vk: <VIRTUAL_KEY>" \
  -H "Content-Type: application/json" \
  -d '{"model": "gpt-4o-mini", "messages": [...]}'
```

Configuring disable_auth_on_inference:

> [tab] Web UI
>
> 1. Go to Config → Security
> 2. Toggle Disable Auth on Inference to enable/disable
>
>    Disable Auth on Inference

> [tab] API
>
> ```bash theme={null}
> curl -X PUT http://localhost:8080/api/config \
>   -H "Content-Type: application/json" \
>   -d '{
>     "auth_config": {
>       "disable_auth_on_inference": true
>     }
>   }'
> ```

> [tab] config.json
>
> ```json theme={null}
> {
>   "auth_config": {
>     "is_enabled": true,
>     "disable_auth_on_inference": true
>   }
> }
> ```

## Error Responses

type is a top-level field, beside status_code, and error carries only the
message. A client branching on the refusal reads type, not error.type.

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

A key that is both inactive and expired reports is inactive: the check runs in that
order and answers on the first that matches. The same type and shape covers an expired
key (virtual key has expired) and an access profile that is inactive or expired.

* Rate Limit Exceeded (429): rate_limited, or token_limited / request_limited for the dimension that ran out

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

```json theme={null}
{
  "type": "provider_blocked",
  "status_code": 403,
  "error": {
    "message": "Provider 'anthropic' is not allowed for virtual key 'my-key'"
  }
}
```
