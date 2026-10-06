---
title: "Provider Configuration"
category: quickstart
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/quickstart/gateway/provider-configuration.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Provider Configuration."
relates_to: ["bifrost-quickstart-gateway-provider-configuration-2"]
---

# Provider Configuration

> Source: https://docs.getbifrost.ai/quickstart/gateway/provider-configuration.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Provider Configuration.

> Configure multiple AI providers for custom concurrency, queue sizes, proxy settings, and more.

## Multi-Provider Setup

Configure multiple providers to seamlessly switch between them. This example shows how to configure OpenAI, Anthropic, and Mistral providers.

<Tabs group="provider-config">
  <Tab title="Using Web UI">
    <img src="https://mintcdn.com/bifrost/DI7XIVV33XNLaXJJ/media/ui-provider-configs.png?fit=max&auto=format&n=DI7XIVV33XNLaXJJ&q=85&s=46f2e09550c940eb6b26caa4c23b787b" alt="Provider Configuration Interface" width="3474" height="2260" data-path="media/ui-provider-configs.png" />

    1. Go to **[http://localhost:8080](http://localhost:8080)**
    2. Navigate to **"Model Providers"** in the sidebar
    3. Select provider and configure keys
  </Tab>

## Multi-Provider Setup (cont. 1)

  <Tab title="Using API">
    ```bash theme={null}
    # Add OpenAI provider
    curl --location 'http://localhost:8080/api/providers' \
    --header 'Content-Type: application/json' \
    --data '{
        "provider": "openai",
        "keys": [
            {
                "name": "openai-key-1",
                "value": "env.OPENAI_API_KEY",
                "models": ["*"],
                "weight": 1.0
            }
        ]
    }'

    # Add Anthropic provider
    curl --location 'http://localhost:8080/api/providers' \
    --header 'Content-Type: application/json' \
    --data '{
        "provider": "anthropic",
        "keys": [
            {
                "name": "anthropic-key-1",
                "value": "env.ANTHROPIC_API_KEY",
                "models": ["*"],
                "weight": 1.0
            }
        ]
    }'

    # Add vLLM (self-hosted OpenAI-compatible server)
    curl --location 'http://localhost:8080/api/providers' \
    --header 'Content-Type: application/json' \
    --data '{
        "provider": "vllm-local",
        "keys": [
            {
                "name": "vllm-key-1",
                "value": "dummy",
                "models": ["*"],
                "weight": 1.0
            }
        ],
        "network_config": {
            "base_url": "http://vllm-endpoint:8000",
            "default_request_timeout_in_seconds": 60
        },
        "custom_provider_config": {
            "base_provider_type": "openai",
            "allowed_requests": {
                "chat_completion": true,
                "chat_completion_stream": true
            }
        }
    }'
    ```
  </Tab>

  <Tab title="Using config.json">
    <Note>Each key in a provider needs to have a unique name.</Note>
