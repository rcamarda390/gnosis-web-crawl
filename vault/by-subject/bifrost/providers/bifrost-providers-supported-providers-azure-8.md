---
title: "Azure: 2. Responses API"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/azure.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Azure: 2. Responses API."
relates_to: ["bifrost-providers-supported-providers-azure", "bifrost-providers-supported-providers-azure-7", "bifrost-providers-supported-providers-azure-9"]
---

# Azure

> Source: https://docs.getbifrost.ai/providers/supported-providers/azure.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Azure: 2. Responses API.

## 2. Responses API

The Responses API is available for both OpenAI and Anthropic models on Azure using the `/openai/v1/responses` endpoint.

## Core Parameter Mapping

| Parameter | Azure Handling | Notes |
| - | - | - |
| `instructions` | Becomes system message | Model-specific conversion |
| `input` | Converted to user message(s) | String or array support |
| `max_output_tokens` | Model-specific field mapping | OpenAI vs Anthropic conversion |
| All other params | Model-specific conversion | Converted per underlying provider |

## OpenAI Models

For OpenAI models (GPT-4, etc.), conversion follows OpenAI's Responses API format.

## Anthropic Models

For Anthropic models (Claude, etc.), conversion follows Anthropic's message format:

* `instructions` becomes system message
* `reasoning` mapped to `thinking` structure

## Endpoint Configuration

<Tabs>
  <Tab title="Gateway">
    ```bash theme={null}
    curl -X POST http://localhost:8080/v1/responses \
      -H "Content-Type: application/json" \
      -d '{
        "model": "azure/claude-3-sonnet",
        "input": "Hello, how are you?",
        "instructions": "You are a helpful assistant",
        "deployment": "my-claude-deployment",
        "endpoint": "https://my-org.openai.azure.com"
      }' \
      -H "api-key: YOUR_AZURE_API_KEY"
    ```
  </Tab>

  <Tab title="Go SDK">
    ```go theme={null}
    resp, err := client.ResponsesRequest(schemas.NewBifrostContext(ctx, schemas.NoDeadline), &schemas.BifrostResponsesRequest{
        Provider: schemas.Azure,
        Model:    "claude-3-sonnet",
        Input:    messages,
        Params: &schemas.ResponsesParameters{
            Instructions: schemas.Ptr("You are a helpful assistant"),
        },
    })
    ```
  </Tab>
</Tabs>

## Special Handling

* Uses `/openai/v1/responses` endpoint
* All request body conversions handled automatically
* Supports raw request body passthrough for advanced cases

**OpenAI Models - gpt-oss Special Message Handling:**
For OpenAI models through Azure, see [OpenAI Responses API documentation](/providers/supported-providers/openai) for details on special gpt-oss model handling regarding reasoning conversion (summaries vs. content blocks).

**Anthropic Models:**
Refer to [Anthropic Responses API](/providers/supported-providers/anthropic#2-responses-api) for parameter details.

***

## 3. Embeddings

Embeddings are supported for OpenAI models only (not available for Anthropic models on Azure).

## Request Parameters

| Parameter | Azure Handling |
| - | - |
| `input` | Direct pass-through |
| `model` | Mapped to deployment |
| `dimensions` | Direct pass-through (when supported) |

<Tabs>
  <Tab title="Gateway">
    ```bash theme={null}
    curl -X POST http://localhost:8080/v1/embeddings \
      -H "Content-Type: application/json" \
      -d '{
        "model": "text-embedding-3-small",
        "input": ["text to embed"],
        "deployment": "my-embedding-deployment"
      }' \
      -H "api-key: YOUR_AZURE_API_KEY"
    ```
  </Tab>

  <Tab title="Go SDK">
    ```go theme={null}
    resp, err := client.EmbeddingRequest(schemas.NewBifrostContext(ctx, schemas.NoDeadline), &schemas.BifrostEmbeddingRequest{
        Provider: schemas.Azure,
        Model:    "text-embedding-3-small",
        Input: &schemas.EmbeddingInput{
            Texts: []string{"text to embed"},
        },
    })
    ```
  </Tab>
</Tabs>

## Response Conversion

Embeddings response is passed through directly from Azure OpenAI with standard format:

```json theme={null}
{
  "data": [
    {
      "object": "embedding",
      "embedding": [0.1234, -0.5678, ...],
      "index": 0
    }
  ],
  "model": "text-embedding-3-small",
  "usage": {
    "prompt_tokens": 10,
    "total_tokens": 10
  }
}
```

***

## 4. Files API

Files operations are supported for OpenAI models only.

## Supported Operations

| Operation | Support |
| - | - |
| Upload | ✅ |
| List | ✅ |
| Retrieve | ✅ |
| Delete | ✅ |
| Get Content | ✅ |

Files are stored in Azure and can be used with batch operations.

***

## 5. Image Generation

Image Generation is supported for OpenAI models on Azure and uses the OpenAI-compatible format.
