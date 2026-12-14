---
title: "Provider Configuration: Custom Concurrency and Buffer Size"
category: quickstart
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/quickstart/gateway/provider-configuration.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Provider Configuration: Custom Concurrency and Buffer Size."
relates_to:
  - by-subject/bifrost/quickstart/bifrost-quickstart-gateway-provider-configuration.md
  - by-subject/bifrost/quickstart/bifrost-quickstart-gateway-provider-configuration-4.md
  - by-subject/bifrost/quickstart/bifrost-quickstart-gateway-provider-configuration-6.md
---

# Provider Configuration

> Source: https://docs.getbifrost.ai/quickstart/gateway/provider-configuration.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Provider Configuration: Custom Concurrency and Buffer Size.

## Custom Concurrency and Buffer Size

Fine-tune performance by adjusting worker concurrency and queue sizes per provider (defaults are 1000 workers and 5000 queue size). This example gives OpenAI higher limits (100 workers, 500 queue) for high throughput, while Anthropic gets conservative limits to respect their rate limits.

> [tab] Using Web UI
>
> Concurrency Configuration Interface
>
> 1. Navigate to "Model Providers" → "Configurations" → {Provider} → "Provider level configuration" → "Performance tuning"
> 2. Set Concurrency: Worker count (100 for OpenAI, 25 for Anthropic)
> 3. Set Buffer Size: Queue size (500 for OpenAI, 100 for Anthropic)
> 4. Save configuration

> [tab] Using API
>
> ```bash theme={null}
> # OpenAI with high throughput settings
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
>     "concurrency_and_buffer_size": {
>         "concurrency": 100,
>         "buffer_size": 500
>     }
> }'
>
> # Anthropic with conservative settings
> curl --location 'http://localhost:8080/api/providers' \
> --header 'Content-Type: application/json' \
> --data '{
>     "provider": "anthropic",
>     "keys": [
>         {
>             "name": "openai-key-1",
>             "value": "env.ANTHROPIC_API_KEY",
>             "models": ["*"],
>             "weight": 1.0
>         }
>     ],
>     "concurrency_and_buffer_size": {
>         "concurrency": 25,
>         "buffer_size": 100
>     }
> }'
> ```

## Custom Concurrency and Buffer Size (cont. 1)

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
>       "concurrency_and_buffer_size": {
>         "concurrency": 100,
>         "buffer_size": 500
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
>       "concurrency_and_buffer_size": {
>         "concurrency": 25,
>         "buffer_size": 100
>       }
>     }
>   }
> }
> ```
