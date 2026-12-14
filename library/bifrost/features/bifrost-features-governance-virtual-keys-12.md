---
title: "Virtual Keys: Key Expiry (cont. 1)"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/governance/virtual-keys.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Virtual Keys: Key Expiry (cont. 1)."
relates_to:
  - by-subject/bifrost/features/bifrost-features-governance-virtual-keys.md
  - by-subject/bifrost/features/bifrost-features-governance-virtual-keys-11.md
  - by-subject/bifrost/features/bifrost-features-governance-virtual-keys-13.md
---

# Virtual Keys

> Source: https://docs.getbifrost.ai/features/governance/virtual-keys.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Virtual Keys: Key Expiry (cont. 1).

## Key Expiry (cont. 1)

> [tab] API
>
> Create with expiry:
>
> ```bash theme={null}
> curl -X POST http://localhost:8080/api/governance/virtual-keys \
>   -H "Content-Type: application/json" \
>   -d '{
>     "name": "Contractor API Key",
>     "provider_configs": [
>       {
>         "provider": "openai",
>         "allowed_models": ["gpt-4o-mini"],
>         "key_ids": ["*"]
>       }
>     ],
>     "expires_at": "2027-01-01T00:00:00Z",
>     "delete_after_expire": true
>   }'
> ```
>
> Set or extend expiry on an existing key:
>
> ```bash theme={null}
> curl -X PUT http://localhost:8080/api/governance/virtual-keys/{vk_id} \
>   -H "Content-Type: application/json" \
>   -d '{"expires_at": "2027-02-01T00:00:00Z"}'
> ```
>
> Clear expiry (key never expires again):
>
> ```bash theme={null}
> curl -X PUT http://localhost:8080/api/governance/virtual-keys/{vk_id} \
>   -H "Content-Type: application/json" \
>   -d '{"expires_at": ""}'
> ```
>
> Timestamps must be RFC3339 and in the future; otherwise the API returns 400. On update, omitting expires_at leaves the current expiry unchanged. delete_after_expire can be sent on create or update: omit it to follow client.delete_expired_virtual_keys, send true or false to decide for this key, or send null on update to go back to inheriting. Any value is rejected with 400 when the key has no expiry.
>
> Expired key rejection:
>
> ```json theme={null}
> {
>   "type": "access_blocked",
>   "status_code": 403,
>   "error": {
>     "message": "virtual key has expired"
>   }
> }
> ```

## Key Expiry (cont. 2)

> [tab] config.json
>
> ```json theme={null}
> {
>   "governance": {
>     "virtual_keys": [
>       {
>         "id": "vk-contractor",
>         "name": "Contractor API Key",
>         "value": "sk-bf-*",
>         "provider_configs": [
>           {
>             "provider": "openai",
>             "allowed_models": ["gpt-4o-mini"],
>             "key_ids": ["*"]
>           }
>         ],
>         "expires_at": "2027-01-01T00:00:00Z"
>       }
>     ]
>   }
> }
> ```
>
> > [!NOTE]
> >
> > For config-managed virtual keys the file is the source of truth: removing expires_at from the file clears the expiry on the next sync.

## Authentication and Virtual Keys

Virtual keys and HTTP authentication are independent layers that can work together:

| Layer | Purpose | Headers |
| - | - | - |
| Authentication | Validates user identity | Authorization: Basic/Bearer <credentials>, or on Enterprise, Authorization: Bearer <idp-token> |
| Virtual Keys | Request routing and governance | x-bf-vk, Authorization[^1], x-api-key, x-goog-api-key |

[^1]: Authorization can carry virtual keys only when auth is disabled (disable_auth_on_inference: true). When auth is enabled, Authorization is consumed by authentication and cannot be used for virtual keys.

When disable_auth_on_inference: true (auth disabled):

Virtual keys can be passed via any supported header without additional authentication:

```bash theme={null}
# Using x-bf-vk header
curl -X POST http://localhost:8080/v1/chat/completions \
  -H "x-bf-vk: <VIRTUAL_KEY>" \
  -H "Content-Type: application/json" \
  -d '{"model": "gpt-4o-mini", "messages": [...]}'

# Using Authorization header (OpenAI style)
curl -X POST http://localhost:8080/v1/chat/completions \
  -H "Authorization: Bearer <VIRTUAL_KEY>" \
  -H "Content-Type: application/json" \
  -d '{"model": "gpt-4o-mini", "messages": [...]}'
```
