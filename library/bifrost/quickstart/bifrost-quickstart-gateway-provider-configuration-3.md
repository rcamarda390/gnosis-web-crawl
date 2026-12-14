---
title: "Provider Configuration: Model-Specific Keys"
category: quickstart
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/quickstart/gateway/provider-configuration.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Provider Configuration: Model-Specific Keys."
relates_to:
  - by-subject/bifrost/quickstart/bifrost-quickstart-gateway-provider-configuration.md
  - by-subject/bifrost/quickstart/bifrost-quickstart-gateway-provider-configuration-2.md
  - by-subject/bifrost/quickstart/bifrost-quickstart-gateway-provider-configuration-4.md
---

# Provider Configuration

> Source: https://docs.getbifrost.ai/quickstart/gateway/provider-configuration.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Provider Configuration: Model-Specific Keys.

## Model-Specific Keys

Use different API keys for specific models, allowing you to manage access controls and billing separately. This example uses a premium key for advanced reasoning models (o1-preview, o1-mini) and a standard key for regular GPT models.

> [tab] Using Web UI
>
> Model-Specific Keys Interface
>
> 1. Navigate to "Model Providers" → "Configurations" → "OpenAI"
> 2. Add first key with models: ["gpt-4o", "gpt-4o-mini"]
> 3. Add premium key with models: ["o1-preview", "o1-mini"]
> 4. Save configuration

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
>             "models": ["gpt-4o", "gpt-4o-mini"],
>             "weight": 1.0
>         },
>         {
>             "name": "openai-key-2",
>             "value": "env.OPENAI_API_KEY_PREMIUM",
>             "models": ["o1-preview", "o1-mini"],
>             "weight": 1.0
>         }
>     ]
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
>           "models": ["gpt-4o", "gpt-4o-mini"],
>           "weight": 1.0
>         },
>         {
>           "name": "openai-key-2",
>           "value": "env.OPENAI_API_KEY_PREMIUM",
>           "models": ["o1-preview", "o1-mini"],
>           "weight": 1.0
>         }
>       ]
>     }
>   }
> }
> ```

## Custom Base URL

Override the default API endpoint for a provider. This is useful for connecting to self-hosted models, local development servers, or OpenAI-compatible APIs like vLLM, Ollama, or LiteLLM.

> [tab] Using Web UI
>
> <video autoPlay playsInline muted>
>   <source src="https://mintcdn.com/bifrost/QhwzFTmnYXQflIop/media/custom-base-url.mp4?fit=max&auto=format&n=QhwzFTmnYXQflIop&q=85&s=dc5f4842c4e6ec2a423731f1eda5e201" type="video/mp4" />
> </video>
>
> 1. Navigate to "Model Providers" → "Configurations" → "OpenAI" → "Provider level configuration" → "Network config"
> 2. Set Base URL: http://localhost:8000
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
>     "network_config": {
>         "base_url": "http://localhost:8000"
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
>         "base_url": "http://localhost:8000"
>       }
>     }
>   }
> }
> ```

> [!NOTE]
>
> For self-hosted providers like Ollama and SGL, base_url is required. For
> standard providers, it's optional and overrides the default endpoint.
