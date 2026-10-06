---
title: "Azure Model Router: Adding Azure Foundry as a custom provider (cont. 1)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/azure-model-router.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Azure Model Router: Adding Azure Foundry as a custom provider (cont. 1)."
relates_to: ["bifrost-providers-supported-providers-azure-model-router"]
---

# Azure Model Router

> Source: https://docs.getbifrost.ai/providers/supported-providers/azure-model-router.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Azure Model Router: Adding Azure Foundry as a custom provider (cont. 1).

## Adding Azure Foundry as a custom provider (cont. 1)

  <Tab title="config.json">
    ```json theme={null}
    {
        "providers": {
            "azure-foundry": {
                "keys": [
                    {
                        "name": "azure-foundry-key-1",
                        "value": "env.AZURE_API_KEY",
                        "models": ["*"],
                        "weight": 1.0
                    }
                ],
                "network_config": {
                    "base_url": "https://<your-resource>.ai.azure.com/openai"
                },
                "custom_provider_config": {
                    "base_provider_type": "openai",
                    "allowed_requests": {
                        "responses": true,
                        "responses_stream": true
                    },
                    "request_path_overrides": {
                        "responses": "https://<your-resource>.ai.azure.com/api/projects/<your-project>/openai/v1/responses",
                        "responses_stream": "https://<your-resource>.ai.azure.com/api/projects/<your-project>/openai/v1/responses"
                    }
                }
            }
        }
    }
    ```

    | Field | Type | Required | Description |
    | - | - | - | - |
    | `custom_provider_config.base_provider_type` | string | Yes | Must be `openai` so requests are shaped as OpenAI-compatible calls |
    | `custom_provider_config.allowed_requests` | object | No | Restricts this provider to only the request types you enable |
    | `custom_provider_config.request_path_overrides` | object | No | Full URL per request type; bypasses `network_config.base_url` |
    | `network_config.base_url` | string | No | Used for any request type without a full-URL override |
  </Tab>
</Tabs>

## Adding Azure Foundry as a custom provider (cont. 2)

<Note>
  If you also want Chat Completions routed through this same custom provider instead of the native Azure provider, enable `chat_completion` / `chat_completion_stream` in `allowed_requests` and add matching entries in `request_path_overrides`. Otherwise, keep using the native Azure provider for Chat Completions and this custom provider only for Responses.
</Note>

***

## Usage

Call the Responses endpoint using the `azure-foundry` custom provider and your model-router deployment name:

```bash theme={null}
curl -X POST http://localhost:8080/v1/responses \
  -H "Content-Type: application/json" \
  -d '{
    "model": "azure-foundry/model-router",
    "input": "Write a short haiku about gateways."
  }'
```

<Note>
  If you need to inspect provider-specific extra parameters, enable [Send Back Raw Response](/providers/request-options#send-back-raw-response). If you do not want those raw bytes persisted in logs, also set [Store Raw Request/Response](/providers/request-options#store-raw-request/response).
</Note>

***

## Limitations

* Chat Completions for model-router deployments works through the native Azure provider; no extra configuration is needed.
* Responses support for model-router requires the custom-provider workaround on this page until native support is added to the Azure provider.
* This page does not change Azure authentication or endpoint setup for the native Azure provider - see the [Azure provider guide](./azure) for that.

## Related docs

* [Azure](./azure)
* [Custom Providers](../custom-providers)
* [Request Options](/providers/request-options)

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
