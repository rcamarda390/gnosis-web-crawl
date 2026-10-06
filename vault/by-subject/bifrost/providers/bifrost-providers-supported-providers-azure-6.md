---
title: "Azure: 3. Direct Authentication (API Key) (cont. 2)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/azure.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Azure: 3. Direct Authentication (API Key) (cont. 2)."
relates_to: ["bifrost-providers-supported-providers-azure", "bifrost-providers-supported-providers-azure-5", "bifrost-providers-supported-providers-azure-7"]
---

# Azure

> Source: https://docs.getbifrost.ai/providers/supported-providers/azure.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Azure: 3. Direct Authentication (API Key) (cont. 2).

## 3. Direct Authentication (API Key) (cont. 2)

| Field | Required | Default | Description |
| - | - | - | - |
| `endpoint` | Yes | - | Azure OpenAI resource endpoint URL |
| `client_id` | No | - | Entra ID client ID (Service Principal auth) |
| `client_secret` | No | - | Entra ID client secret (Service Principal auth) |
| `tenant_id` | No | - | Entra ID tenant ID (Service Principal auth) |
| `scopes` | No | `["https://cognitiveservices.azure.com/.default"]` | OAuth scopes for token requests |

**Key-level fields:**

| Field | Required | Description |
| - | - | - |
| `aliases` | No | Map model names to Azure deployment IDs (v1.5.0-prerelease2+) |
| `value` | No | Azure API key (leave empty for Entra ID or managed identity) |
| `models` | Yes | Models this key can serve; use `["*"]` to allow all |

***

## Beta Headers

For Anthropic models on Azure, Bifrost validates `anthropic-beta` headers and drops unsupported headers from the request. Azure supports most Anthropic beta features.

**Supported**: `computer-use-*`, `structured-outputs-*`, `advanced-tool-use-*`, `mcp-client-*`, `prompt-caching-scope-*`, `compact-*`, `context-management-*`, `files-api-*`, `interleaved-thinking-*`, `skills-*`, `context-1m-*`, `redact-thinking-*`

**Not supported**: `fast-mode-*`

You can override these defaults per provider via the **Beta Headers** tab in provider configuration or via [`beta_header_overrides`](/quickstart/gateway/provider-configuration#beta-header-overrides). See the full support matrix in the [Anthropic provider docs](/providers/supported-providers/anthropic#beta-headers).

<Frame>
  <img src="https://mintcdn.com/bifrost/ywAmWSjmbrf-3qJw/media/azure-setting-anthropic-beta-headers.png?fit=max&auto=format&n=ywAmWSjmbrf-3qJw&q=85&s=23375d4228e844368e526e9ffb8a3ab9" alt="Azure Beta Headers configuration tab showing supported and unsupported Anthropic beta features with override options" width="2238" height="2646" data-path="media/azure-setting-anthropic-beta-headers.png" />
</Frame>

***

## 1. Chat Completions

## Core Parameter Mapping

| Parameter | Azure Handling | Notes |
| - | - | - |
| `model` | Mapped to `deployment_id` | Supports version matching and base model matching |
| `max_completion_tokens` | Direct pass-through | OpenAI models only |
| `temperature`, `top_p` | Direct pass-through | Same across all models |
| All other params | Model-specific conversion | Converted per underlying provider (OpenAI/Anthropic) |

## Authentication Configuration

Azure uses custom endpoint and deployment configuration:

<Tabs>
  <Tab title="Gateway">
    ```bash theme={null}
    curl -X POST http://localhost:8080/v1/chat/completions \
      -H "Content-Type: application/json" \
      -d '{
        "model": "azure/gpt-4-deployment",
        "messages": [{"role": "user", "content": "Hello"}],
        "deployment": "my-gpt4-deployment",
        "endpoint": "https://my-org.openai.azure.com"
      }' \
      -H "api-key: YOUR_AZURE_API_KEY"
    ```
  </Tab>

  <Tab title="Go SDK">
    ```go theme={null}
    resp, err := client.ChatCompletionRequest(schemas.NewBifrostContext(ctx, schemas.NoDeadline), &schemas.BifrostChatRequest{
        Provider: schemas.Azure,
        Model:    "gpt-4",
        Input:    messages,
        Params: &schemas.ChatParameters{
            ExtraParams: map[string]interface{}{
                "deployment": "my-gpt4-deployment",
                "endpoint": "https://my-org.openai.azure.com",
            },
        },
    })
    ```
  </Tab>
</Tabs>
