---
title: "Auto Prompt Caching: Configuration"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/prompt-caching.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Auto Prompt Caching: Configuration."
relates_to:
  - by-subject/bifrost/features/bifrost-features-prompt-caching.md
  - by-subject/bifrost/features/bifrost-features-prompt-caching-2.md
  - by-subject/bifrost/features/bifrost-features-prompt-caching-4.md
---

# Auto Prompt Caching

> Source: https://docs.getbifrost.ai/features/prompt-caching.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Auto Prompt Caching: Configuration.

## Configuration

Prompt caching is configured per provider. Three settings are available:

| Field | Type | Required | Description |
| - | - | - | - |
| auto_inject | boolean | Yes | Mark the first cacheable content block when the caller supplied no markers. |
| ttl | string | No | Lifetime requested for injected markers. The only accepted value is "1h". Omit it for the provider default (5 minutes on Anthropic). Providers that cannot carry a TTL ignore it. |
| cache_control_injection_points | array | No | Target specific messages instead of the first cacheable block. When set, this replaces auto_inject rather than adding to it. See Injection points. |

> [tab] Web UI
>
> 1. Open Model Providers and select the provider you want to configure.
> 2. Click Edit Provider Config to open the provider configuration sheet.
> 3. Select the Prompt Caching tab.
>
> Prompt Caching tab in the provider configuration sheet
>
> 4. Turn on Auto-inject cache breakpoints.
> 5. Optionally change Cache TTL from Provider default (5 minutes) to 1 hour.
> 6. Optionally click Add injection point and set a Role, an Index, or both for each point. Adding any point replaces the default first-block strategy.
>
> Injection points editor in the Prompt Caching tab
>
> 7. Click Save Prompt Caching.

## Configuration (cont. 1)

> [tab] API
>
> Update the provider with a prompt_cache block. The endpoint replaces the provider-level
> configuration, so send your existing network and concurrency settings alongside it.
>
> ```bash theme={null}
> curl --location --request PUT 'http://localhost:8080/api/providers/anthropic' \
> --header 'Content-Type: application/json' \
> --data '{
>     "network_config": {
>         "default_request_timeout_in_seconds": 30,
>         "max_retries": 0
>     },
>     "concurrency_and_buffer_size": {
>         "concurrency": 1000,
>         "buffer_size": 5000
>     },
>     "prompt_cache": {
>         "auto_inject": true,
>         "ttl": "1h"
>     }
> }'
> ```
>
> To turn injection off again, send "prompt_cache": {"auto_inject": false}. To remove
> the block entirely, send "prompt_cache": null. Omitting the field leaves the current
> value untouched.
>
> Response:
>
> ```json theme={null}
> {
>   "name": "anthropic",
>   "network_config": { "...": "..." },
>   "concurrency_and_buffer_size": { "concurrency": 1000, "buffer_size": 5000 },
>   "prompt_cache": {
>     "auto_inject": true,
>     "ttl": "1h"
>   },
>   "provider_status": "active"
> }
> ```
>
> A ttl other than "1h", an unknown role, or a location other than "message" is
> rejected with 400 Bad Request and a message starting with
> prompt cache validation failed.
