---
title: "What is an integration?: Direct API Usage"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/what-is-an-integration.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use What is an integration?: Direct API Usage."
relates_to:
  - by-subject/bifrost/integrations/bifrost-integrations-what-is-an-integration.md
  - by-subject/bifrost/integrations/bifrost-integrations-what-is-an-integration-3.md
---

# What is an integration?

> Source: https://docs.getbifrost.ai/integrations/what-is-an-integration.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use What is an integration?: Direct API Usage.

## Direct API Usage

For custom HTTP clients or when you have existing provider-specific setup and want to use Bifrost gateway without restructuring your codebase:

```python {5,18,31,} theme={null}
import requests

# Fully OpenAI compatible endpoint
response = requests.post(
    "http://localhost:8080/openai/v1/chat/completions",
    headers={
        "Authorization": f"Bearer {openai_key}",
        "Content-Type": "application/json"
    },
    json={
        "model": "gpt-4o-mini",
        "messages": [{"role": "user", "content": "Hello!"}]
    }
)

# Fully Anthropic compatible endpoint
response = requests.post(
    "http://localhost:8080/anthropic/v1/messages",
    headers={
        "Content-Type": "application/json",
    },
    json={
        "model": "claude-3-sonnet-20240229",
        "max_tokens": 1000,
        "messages": [{"role": "user", "content": "Hello!"}]
    }
)

# Fully Google GenAI compatible endpoint
response = requests.post(
    "http://localhost:8080/genai/v1beta/models/gemini-1.5-flash/generateContent",
    headers={
        "Content-Type": "application/json",
    },
    json={
        "contents": [
            {"parts": [{"text": "Hello!"}]}
        ],
        "generation_config": {
            "max_output_tokens": 1000,
            "temperature": 1
        }
    }
)
```

## Listing Models

All integrations support listing available models through their respective list models endpoints (e.g., /openai/v1/models, /anthropic/v1/models). By default, list models requests return models from all configured providers in Bifrost.

## Filtering by Provider

You can control which provider's models to list using the x-bf-list-models-provider header:

> [tab] Python
>
> ```python theme={null}
> import openai
>
> client = openai.OpenAI(
>     base_url="http://localhost:8080/openai",
>     api_key="<YOUR-BIFROST-VIRTUAL-KEY>"  # Replace with your actual Bifrost virtual key.
> )
>
> # List models from all providers (default behavior)
> all_models = client.models.list()
>
> # List models from a specific provider only
> openai_models = client.models.list(
>     extra_headers={
>         "x-bf-list-models-provider": "openai"
>     }
> )
>
> anthropic_models = client.models.list(
>     extra_headers={
>         "x-bf-list-models-provider": "anthropic"
>     }
> )
> ```

> [tab] JavaScript
>
> ```javascript theme={null}
> import OpenAI from "openai";
>
> const openai = new OpenAI({
>   baseURL: "http://localhost:8080/openai",
>   apiKey: "<YOUR-BIFROST-VIRTUAL-KEY>", // Replace with your actual Bifrost virtual key.
> });
>
> // List models from all providers (default behavior)
> const allModels = await openai.models.list();
>
> // List models from a specific provider only
> const openaiModels = await openai.models.list({
>   headers: {
>     "x-bf-list-models-provider": "openai",
>   },
> });
>
> const anthropicModels = await openai.models.list({
>   headers: {
>     "x-bf-list-models-provider": "anthropic",
>   },
> });
> ```

> [tab] cURL
>
> ```bash theme={null}
> # List models from all providers (default)
> curl http://localhost:8080/openai/v1/models
>
> # List models from specific provider
> curl http://localhost:8080/openai/v1/models \
>   -H "x-bf-list-models-provider: openai"
>
> # Explicitly request all providers
> curl http://localhost:8080/openai/v1/models \
>   -H "x-bf-list-models-provider: all"
> ```

## Header Behavior

| Header Value | Behavior |
| - | - |
| Not set (default) | Lists models from all configured providers |
| all | Lists models from all configured providers |
| openai | Lists models from OpenAI provider only |
| anthropic | Lists models from Anthropic provider only |
| vertex | Lists models from Vertex AI provider only |
| Any valid provider | Lists models from that specific provider |

## Response Fields

When listing models from all providers, some provider-specific fields may be empty or contain default values if the information is not available from all providers. This is normal behavior as different providers expose different model metadata.
