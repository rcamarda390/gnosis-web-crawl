---
title: "Provider Setup: OAuth-minted keys (oauth_key_config) (cont. 2)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/config-json/providers.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Provider Setup: OAuth-minted keys (oauth_key_config) (cont. 2)."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-providers.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-providers-2.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-providers-4.md
---

# Provider Setup

> Source: https://docs.getbifrost.ai/deployment-guides/config-json/providers.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Provider Setup: OAuth-minted keys (oauth_key_config) (cont. 2).

## OAuth-minted keys (oauth_key_config) (cont. 2)

| Field | Type | Description |
| - | - | - |
| prompt_cache.auto_inject | boolean | Mark the first cacheable block when the caller sent no cache markers. Off by default |
| prompt_cache.ttl | string | Lifetime for injected markers. Only "1h" is accepted; omit for the provider default |
| prompt_cache.cache_control_injection_points | array | Target specific messages by role and/or index. Replaces the first-block strategy when set |

> [tab] OpenAI
>
> ### OpenAI
>
> Supports multiple keys with weighted load balancing. Mark one key with use_for_batch_api: true to designate it for the Batch API.
>
> ```json theme={null}
> {
>   "providers": {
>     "openai": {
>       "keys": [
>         {
>           "name": "openai-primary",
>           "value": "env.OPENAI_KEY_1",
>           "models": ["*"],
>           "weight": 2.0
>         },
>         {
>           "name": "openai-secondary",
>           "value": "env.OPENAI_KEY_2",
>           "models": ["gpt-4o-mini"],
>           "weight": 1.0
>         },
>         {
>           "name": "openai-batch",
>           "value": "env.OPENAI_KEY_BATCH",
>           "models": ["*"],
>           "weight": 1.0,
>           "use_for_batch_api": true
>         }
>       ],
>       "network_config": {
>         "default_request_timeout_in_seconds": 120,
>         "max_retries": 3,
>         "retry_backoff_initial": 500,
>         "retry_backoff_max": 5000
>       }
>     }
>   }
> }
> ```

## OAuth-minted keys (oauth_key_config) (cont. 3)

> [tab] Anthropic
>
> ### Anthropic
>
> ```json theme={null}
> {
>   "providers": {
>     "anthropic": {
>       "keys": [
>         {
>           "name": "anthropic-primary",
>           "value": "env.ANTHROPIC_KEY_1",
>           "models": ["*"],
>           "weight": 1.0
>         },
>         {
>           "name": "anthropic-secondary",
>           "value": "env.ANTHROPIC_KEY_2",
>           "models": ["*"],
>           "weight": 1.0
>         }
>       ],
>       "network_config": {
>         "default_request_timeout_in_seconds": 180
>       }
>     }
>   }
> }
> ```
>
> Override Anthropic beta headers (optional):
>
> ```json theme={null}
> {
>   "providers": {
>     "anthropic": {
>       "keys": [
>         {
>           "name": "primary",
>           "value": "env.ANTHROPIC_API_KEY",
>           "models": ["*"],
>           "weight": 1.0
>         }
>       ],
>       "network_config": {
>         "beta_header_overrides": {
>           "redact-thinking-": true
>         }
>       }
>     }
>   }
> }
> ```
