---
title: "Provider Configuration: Making Requests"
category: quickstart
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/quickstart/gateway/provider-configuration.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Provider Configuration: Making Requests."
relates_to:
  - by-subject/bifrost/quickstart/bifrost-quickstart-gateway-provider-configuration.md
  - by-subject/bifrost/quickstart/bifrost-quickstart-gateway-provider-configuration-3.md
---

# Provider Configuration

> Source: https://docs.getbifrost.ai/quickstart/gateway/provider-configuration.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Provider Configuration: Making Requests.

## Making Requests

Once providers are configured, you can make requests to any specific provider. This example shows how to send a request directly to OpenAI's GPT-4o Mini model. Bifrost handles the provider-specific API formatting automatically.

```bash theme={null}
curl --location 'http://localhost:8080/v1/chat/completions' \
--header 'Content-Type: application/json' \
--data '{
    "model": "openai/gpt-4o-mini",
    "messages": [
        {"role": "user", "content": "Hello!"}
    ]
}'
```

## Environment Variables

Set up your API keys for the providers you want to use. Bifrost supports both direct key values and environment variable references with the env. prefix:

```bash theme={null}
export OPENAI_API_KEY="your-openai-api-key"
export ANTHROPIC_API_KEY="your-anthropic-api-key"
export MISTRAL_API_KEY="your-mistral-api-key"
export CEREBRAS_API_KEY="your-cerebras-api-key"
export DEEPSEEK_API_KEY="your-deepseek-api-key"
export GROQ_API_KEY="your-groq-api-key"
export COHERE_API_KEY="your-cohere-api-key"
```

Environment Variable Handling:

* Use "value": "env.VARIABLE_NAME" to reference environment variables
* Use "value": "sk-proj-xxxxxxxxx" to pass keys directly
* All sensitive data is automatically redacted in GET requests and UI responses for security

## Weighted Load Balancing

Distribute requests across multiple API keys or providers based on custom weights. This example shows how to split traffic 70/30 between two OpenAI keys, useful for managing rate limits or costs across different accounts.

> [tab] Using Web UI
>
> Weighted Load Balancing Interface
>
> 1. Navigate to "Model Providers" → "Configurations" → "OpenAI"
> 2. Click "Add Key" to add multiple keys
> 3. Set weight values (0.7 and 0.3)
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
>             "value": "env.OPENAI_API_KEY_1",
>             "models": ["*"],
>             "weight": 0.7
>         },
>         {
>             "name": "openai-key-2",
>             "value": "env.OPENAI_API_KEY_2",
>             "models": ["*"],
>             "weight": 0.3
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
>           "value": "env.OPENAI_API_KEY_1",
>           "models": ["*"],
>           "weight": 0.7
>         },
>         {
>           "name": "openai-key-2",
>           "value": "env.OPENAI_API_KEY_2",
>           "models": ["*"],
>           "weight": 0.3
>         }
>       ]
>     }
>   }
> }
> ```
