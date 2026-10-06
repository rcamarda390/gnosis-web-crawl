---
title: "Virtual Keys: Authentication and Virtual Keys"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/governance/virtual-keys.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Virtual Keys: Authentication and Virtual Keys."
relates_to: ["bifrost-features-governance-virtual-keys", "bifrost-features-governance-virtual-keys-9", "bifrost-features-governance-virtual-keys-11"]
---

# Virtual Keys

> Source: https://docs.getbifrost.ai/features/governance/virtual-keys.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Virtual Keys: Authentication and Virtual Keys.

## Authentication and Virtual Keys

Virtual keys and HTTP authentication are **independent layers** that can work together:

| Layer | Purpose | Headers |
| - | - | - |
| **Authentication** | Validates user identity | `Authorization: Basic/Bearer <credentials>` |
| **Virtual Keys** | Request routing and governance | `x-bf-vk`, `Authorization`[^1], `x-api-key`, `x-goog-api-key` |

[^1]: Authorization can carry virtual keys only when auth is disabled (`disable_auth_on_inference: true`). When auth is enabled, Authorization is consumed by authentication and cannot be used for virtual keys.

**When `disable_auth_on_inference: true` (auth disabled):**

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

## Listing models with a virtual key

When you call `GET /v1/models` with a virtual key, Bifrost **only lists (and only queries) providers that are allowed by that virtual key**. This avoids unnecessary “provider not allowed” errors in logs and keeps error-rate metrics meaningful. A key with `allow_all_providers` enabled lists and queries every configured provider.

```bash theme={null}
# Lists models across providers allowed by the virtual key
curl -sS "http://localhost:8080/v1/models" \
  -H "x-bf-vk: <VIRTUAL_KEY>"
```

If you specify a provider explicitly via `?provider=...`, that provider must still be allowed by the virtual key or the request will be rejected:

```bash theme={null}
# If "anthropic" is not configured/allowed on this virtual key, this returns 403
curl -sS "http://localhost:8080/v1/models?provider=anthropic" \
  -H "x-bf-vk: <VIRTUAL_KEY>"
```

**When `disable_auth_on_inference: false` (auth enabled):**

You must provide both authentication credentials AND the virtual key. Use `x-bf-vk` for the virtual key since the `Authorization` header is used for authentication:

```bash theme={null}
curl -X POST http://localhost:8080/v1/chat/completions \
  -H "Authorization: Basic <base64-credentials>" \
  -H "x-bf-vk: <VIRTUAL_KEY>" \
  -H "Content-Type: application/json" \
  -d '{"model": "gpt-4o-mini", "messages": [...]}'
```

**Configuring `disable_auth_on_inference`:**

<Tabs group="config-method">
  <Tab title="Web UI">
    1. Go to **Config** → **Security**
    2. Toggle **Disable Auth on Inference** to enable/disable

           <img src="https://mintcdn.com/bifrost/-2z3Jil5tfaStalz/media/ui-disable-auth-on-inference.png?fit=max&auto=format&n=-2z3Jil5tfaStalz&q=85&s=15f9dd89c093eb2457c3f63323354f31" alt="Disable Auth on Inference" width="3492" height="2358" data-path="media/ui-disable-auth-on-inference.png" />
  </Tab>

## Listing models with a virtual key (cont. 1)

  <Tab title="API">
    ```bash theme={null}
    curl -X PUT http://localhost:8080/api/config \
      -H "Content-Type: application/json" \
      -d '{
        "auth_config": {
          "disable_auth_on_inference": true
        }
      }'
    ```
  </Tab>

  <Tab title="config.json">
    ```json theme={null}
    {
      "auth_config": {
        "is_enabled": true,
        "disable_auth_on_inference": true
      }
    }
    ```
  </Tab>
</Tabs>
