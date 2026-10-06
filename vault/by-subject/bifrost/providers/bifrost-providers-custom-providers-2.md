---
title: "Custom Providers: How to Configure (cont. 2)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/custom-providers.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Custom Providers: How to Configure (cont. 2)."
relates_to: ["bifrost-providers-custom-providers", "bifrost-providers-custom-providers-3"]
---

# Custom Providers

> Source: https://docs.getbifrost.ai/providers/custom-providers.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Custom Providers: How to Configure (cont. 2).

## How to Configure (cont. 2)

  <Tab title="Using config.json">
    ```json theme={null}
    {
        "providers": {
            "openai-custom": {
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
            }
        }
    }
    ```
  </Tab>

  <Tab title="Go SDK">
    Create a custom provider using the Go SDK by implementing the Account interface with custom provider configuration:
