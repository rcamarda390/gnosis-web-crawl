---
title: "Custom Providers"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/custom-providers.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Custom Providers."
relates_to: ["bifrost-providers-custom-providers-2"]
---

# Custom Providers

> Source: https://docs.getbifrost.ai/providers/custom-providers.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Custom Providers.

> Create custom provider configurations with specific request type restrictions, custom naming, and controlled access patterns.

## What Are Custom Providers?

Custom providers allow you to create multiple instances of the same base provider, each with different configurations and access patterns. The key feature is request type control, which enables you to restrict what operations each custom provider instance can perform.

Think of custom providers as "multiple views" of the same underlying provider - you can create several custom configurations for OpenAI, Anthropic, or any other provider, each optimized for different use cases while sharing the same API keys and base infrastructure.

## Key Benefits

* **Multiple Provider Instances**: Create several configurations of the same base provider (e.g., multiple OpenAI configurations)
* **Request Type Control**: Restrict which operations (chat, embeddings, speech, etc.) each custom provider can perform
* **Custom Naming**: Use descriptive names like "openai-production" or "openai-staging"
* **Provider Reuse**: Maximize the value of your existing provider accounts

## How to Configure

Custom providers are configured using the `custom_provider_config` field, which extends the standard provider configuration. The main purpose is to create multiple instances of the same base provider, each with different request type restrictions.

**Important**: The `allowed_requests` field follows a specific behavior:

* **Omitted entirely**: All operations are allowed (default behavior)
* **Partially specified**: Only explicitly set fields are allowed, others default to `false`
* **Fully specified**: Only the operations you explicitly enable are allowed
* **Present but empty object (`{}`)**: All fields are set to false

<Tabs group="custom-provider-config">
  <Tab title="Using Web UI">
    <img src="https://mintcdn.com/bifrost/haPSvjWru9cl-Jd-/media/ui-custom-provider.png?fit=max&auto=format&n=haPSvjWru9cl-Jd-&q=85&s=a5cd6224d2a5513bacd5f5e9b559d267" alt="Provider Configuration Interface" width="3492" height="2358" data-path="media/ui-custom-provider.png" />

    1. Go to **[http://localhost:8080](http://localhost:8080)**
    2. Navigate to **"Providers"** in the sidebar
    3. Click **"Add New Provider"**
    4. Choose a unique provider name (e.g., "openai-custom")
    5. Select the base provider type (e.g., "openai")
    6. Configure which request types are allowed
    7. Save configuration
  </Tab>

## How to Configure (cont. 1)

  <Tab title="Using API">
    ```bash theme={null}
    # Create a chat-only custom provider
    curl --location 'http://localhost:8080/api/providers' \
    --header 'Content-Type: application/json' \
    --data '{
        "provider": "openai-custom",
        "keys": [
            {
                "name": "openai-custom-key-1",
                "value": "env.OPENAI_API_KEY",
                "models": ["*"],
                "weight": 1.0
            }
        ],
        "custom_provider_config": {
            "base_provider_type": "openai",
            "allowed_requests": {
                "list_models": false,
                "text_completion": false,
                "text_completion_stream": false,
                "chat_completion": true,
                "chat_completion_stream": true,
                "responses": false,
                "responses_stream": false,
                "embedding": false,
                "speech": false,
                "speech_stream": false,
                "transcription": false,
                "transcription_stream": false
            },
            "request_path_overrides": {
                "chat_completion": "/v1/chat/completions"
            }
        }
    }'
    ```
  </Tab>
