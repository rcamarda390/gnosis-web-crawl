---
title: "Provider Configuration: Setting Up a Proxy (cont. 1)"
category: quickstart
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/quickstart/gateway/provider-configuration.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Provider Configuration: Setting Up a Proxy (cont. 1)."
relates_to:
  - by-subject/bifrost/quickstart/bifrost-quickstart-gateway-provider-configuration.md
  - by-subject/bifrost/quickstart/bifrost-quickstart-gateway-provider-configuration-7.md
  - by-subject/bifrost/quickstart/bifrost-quickstart-gateway-provider-configuration-9.md
---

# Provider Configuration

> Source: https://docs.getbifrost.ai/quickstart/gateway/provider-configuration.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Provider Configuration: Setting Up a Proxy (cont. 1).

## Setting Up a Proxy (cont. 1)

> [tab] Using config.json
>
> ```json theme={null}
> {
>   "providers": {
>     "openai": {
>       "keys": [
>         {
>           "name": "openai-key-1",
>           "value": "env.OPENAI_API_KEY",
>           "models": ["*"],
>           "weight": 1.0
>         }
>       ],
>       "proxy_config": {
>         "type": "http",
>         "url": "http://localhost:8000"
>       }
>     },
>     "anthropic": {
>       "keys": [
>         {
>           "name": "anthropic-key-1",
>           "value": "env.ANTHROPIC_API_KEY",
>           "models": ["*"],
>           "weight": 1.0
>         }
>       ],
>       "proxy_config": {
>         "type": "socks5",
>         "url": "http://localhost:8000",
>         "username": "user",
>         "password": "password"
>       }
>     }
>   }
> }
> ```

## Send Back Raw Response

Include the original provider response alongside Bifrost's standardized response format. Useful for debugging and accessing provider-specific metadata.

> [!NOTE]
>
> You can override this per request using the x-bf-send-back-raw-response
> header ("true" or "false"), regardless of the provider-level config. See
> [Request Options](by-subject/bifrost/providers/bifrost-providers-request-options.md) for
> details.

> [tab] Using Web UI
>
> Raw Response Configuration Interface
>
> 1. Navigate to "Model Providers" → "Configurations" → {Provider} → "Provider level configuration" → "Performance tuning"
> 2. Toggle "Include Raw Response" to enabled
> 3. Save configuration

> [tab] Using API
>
> ```bash theme={null}
> curl --location 'http://localhost:8080/api/providers' \
> --header 'Content-Type: application/json' \
> --data '{
>     "provider": "openai",
>     "keys": [
>         {
>             "name": "openai-key-1",
>             "value": "env.OPENAI_API_KEY",
>             "models": ["*"],
>             "weight": 1.0
>         }
>     ],
>     "send_back_raw_response": true
> }'
> ```

> [tab] Using config.json
>
> ```json theme={null}
> {
>   "providers": {
>     "openai": {
>       "keys": [
>         {
>           "name": "openai-key-1",
>           "value": "env.OPENAI_API_KEY",
>           "models": ["*"],
>           "weight": 1.0
>         }
>       ],
>       "send_back_raw_response": true
>     }
>   }
> }
> ```

When enabled, the raw provider response appears in extra_fields.raw_response:

```json theme={null}
{
    "choices": [...],
    "usage": {...},
    "extra_fields": {
        "provider": "openai",
        "raw_response": {
            // Original OpenAI response here
        }
    }
}
```
