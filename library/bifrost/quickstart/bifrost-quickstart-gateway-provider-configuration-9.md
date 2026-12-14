---
title: "Provider Configuration: Send Back Raw Request"
category: quickstart
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/quickstart/gateway/provider-configuration.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Provider Configuration: Send Back Raw Request."
relates_to:
  - by-subject/bifrost/quickstart/bifrost-quickstart-gateway-provider-configuration.md
  - by-subject/bifrost/quickstart/bifrost-quickstart-gateway-provider-configuration-8.md
  - by-subject/bifrost/quickstart/bifrost-quickstart-gateway-provider-configuration-10.md
---

# Provider Configuration

> Source: https://docs.getbifrost.ai/quickstart/gateway/provider-configuration.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Provider Configuration: Send Back Raw Request.

## Send Back Raw Request

Include the original request sent to the provider alongside Bifrost's response. Useful for debugging request transformations and verifying what was actually sent to the provider.

> [!NOTE]
>
> You can override this per request using the x-bf-send-back-raw-request
> header ("true" or "false"), regardless of the provider-level config. See
> [Request Options](by-subject/bifrost/providers/bifrost-providers-request-options.md) for
> details.

> [tab] Using Web UI
>
> Raw Request Configuration Interface
>
> 1. Navigate to "Model Providers" → "Configurations" → {Provider} → "Provider level configuration" → "Performance tuning"
> 2. Toggle "Include Raw Request" to enabled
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
>     "send_back_raw_request": true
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
>       "send_back_raw_request": true
>     }
>   }
> }
> ```

When enabled, the raw provider request appears in extra_fields.raw_request:

```json theme={null}
{
    "choices": [...],
    "usage": {...},
    "extra_fields": {
        "provider": "openai",
        "raw_request": {
            // Original request sent to OpenAI here
        }
    }
}
```

> [!TIP]
>
> You can enable both send_back_raw_request and send_back_raw_response
> together to see the complete request-response cycle for debugging purposes.

## Store Raw Request/Response

Persist the raw provider request and response in the log record. This is orthogonal to send_back_raw_request and send_back_raw_response - enabling this does not affect whether raw data appears in the API response, and enabling send-back does not automatically store raw data in logs. Enable both to do both.

> [tab] Using Web UI
>
> 1. Navigate to "Model Providers" → "Configurations" → {Provider} → "Provider level configuration" → "Performance tuning"
> 2. Toggle "Store Raw Request/Response" to enabled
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
>     "store_raw_request_response": true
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
>       "store_raw_request_response": true
>     }
>   }
> }
> ```

> [!NOTE]
>
> store_raw_request_response only has effect when the logging plugin is active - raw data is written to the log record by the logging plugin. Without it, enabling this flag captures the data but nothing persists it.
>
> You can override this per request using the x-bf-store-raw-request-response header ("true" or "false"), regardless of the provider-level config. See [Request Options](by-subject/bifrost/providers/bifrost-providers-request-options.md) for details.
