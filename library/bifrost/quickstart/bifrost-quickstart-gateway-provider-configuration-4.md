---
title: "Provider Configuration: Private Network Access"
category: quickstart
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/quickstart/gateway/provider-configuration.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Provider Configuration: Private Network Access."
relates_to:
  - by-subject/bifrost/quickstart/bifrost-quickstart-gateway-provider-configuration.md
  - by-subject/bifrost/quickstart/bifrost-quickstart-gateway-provider-configuration-3.md
  - by-subject/bifrost/quickstart/bifrost-quickstart-gateway-provider-configuration-5.md
---

# Provider Configuration

> Source: https://docs.getbifrost.ai/quickstart/gateway/provider-configuration.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Provider Configuration: Private Network Access.

## Private Network Access

If your provider runs on a private IP address (e.g. a local vLLM or Ollama instance on 192.168.x.x or 10.x.x.x), set allow_private_network: true in network_config. Link-local addresses (169.254.x.x) remain blocked regardless of this setting.

> [tab] Using API
>
> ```bash theme={null}
> curl --location 'http://localhost:8080/api/providers' \
> --header 'Content-Type: application/json' \
> --data '{
>     "provider": "ollama-local",
>     "keys": [
>         {
>             "name": "ollama-key",
>             "value": "dummy",
>             "models": ["*"],
>             "weight": 1.0
>         }
>     ],
>     "network_config": {
>         "base_url": "http://192.168.1.195:8000",
>         "allow_private_network": true
>     }
> }'
> ```

> [tab] Using config.json
>
> ```json theme={null}
> {
>   "providers": {
>     "ollama-local": {
>       "keys": [
>         {
>           "name": "ollama-key",
>           "value": "dummy",
>           "models": ["*"],
>           "weight": 1.0
>         }
>       ],
>       "network_config": {
>         "base_url": "http://192.168.1.195:8000",
>         "allow_private_network": true
>       }
>     }
>   }
> }
> ```

## Managing Retries

Configure retry behavior for handling temporary failures and rate limits. This example sets up exponential backoff with up to 5 retries, starting with 1ms delay and capping at 10 seconds - ideal for handling transient network issues.

> [!NOTE]
>
> For a full explanation of how retries work, key rotation on rate limits, and
> how retries connect with fallbacks, see [Retries &
> Fallbacks](https://docs.getbifrost.ai/features/retries-and-fallbacks.md).

> [tab] Using Web UI
>
> Retry Configuration Interface
>
> 1. Navigate to "Model Providers" → "Configurations" → "OpenAI" → "Provider level configuration" → "Network config"
> 2. Set Max Retries: 5
> 3. Set Initial Backoff: 1 ms
> 4. Set Max Backoff: 10000 ms
> 5. Save configuration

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
>     "network_config": {
>         "max_retries": 5,
>         "retry_backoff_initial": 1,
>         "retry_backoff_max": 10000
>     }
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
>       "network_config": {
>         "max_retries": 5,
>         "retry_backoff_initial": 1,
>         "retry_backoff_max": 10000
>       }
>     }
>   }
> }
> ```
