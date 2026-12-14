---
title: "Azure: Response Conversion"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/azure.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Azure: Response Conversion."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-azure.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-azure-9.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-azure-11.md
---

# Azure

> Source: https://docs.getbifrost.ai/providers/supported-providers/azure.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Azure: Response Conversion.

## Response Conversion

* Non-streaming: Azure responses are unmarshaled directly into BifrostImageGenerationResponse since Bifrost's response schema is a superset of OpenAI's format. All fields are passed through as-is.
* Streaming: Azure streaming responses use Server-Sent Events (SSE) format with the same event types as OpenAI (see [OpenAI Image Generation Streaming](by-subject/bifrost/providers/bifrost-providers-supported-providers-openai.md)).

## Streaming

Image generation streaming is supported and uses OpenAI's streaming format with Server-Sent Events (SSE).

## 6. Image Edit

> [!WARNING]
>
> Requests use multipart/form-data, not JSON.

Image Edit is supported for OpenAI models on Azure and uses the OpenAI-compatible format.

Azure uses the same conversion as OpenAI (see [OpenAI Image Edit](by-subject/bifrost/providers/bifrost-providers-supported-providers-openai.md)):

* Request Conversion: Uses openai.HandleOpenAIImageEditRequest with Azure-specific URL construction
* URL Format: {endpoint}/openai/v1/images/edits
* Authentication: Azure API key or OAuth bearer token (via getAzureAuthHeaders)
* Deployment Mapping: Model identifier mapped to Azure deployment ID
* Response Conversion: Same as OpenAI - responses unmarshaled directly into BifrostImageGenerationResponse
* Streaming: Supported via openai.HandleOpenAIImageEditStreamRequest with Azure-specific URL and authentication

## 7. List Models

## Request Parameters

None required.

## Response Conversion

Lists available models/deployments configured in the Azure key. Response includes model metadata, capabilities, and lifecycle status.

```json theme={null}
{
  "data": [
    {
      "id": "gpt-4",
      "object": "model",
      "created": 1687882411,
      "status": "active",
      "lifecycle_status": "stable",
      "capabilities": {
        "chat_completion": true,
        "embeddings": false
      }
    }
  ]
}
```

## Caveats

> [accordion] Deployment ID Required
>
> Severity: High Behavior: Model names must map to Azure deployment IDs
> Impact: Request fails without valid deployment mapping Code:
> azure.go:145-200

> [accordion] Model Provider Detection
>
> Severity: Medium Behavior: Automatic detection of OpenAI vs Anthropic
> based on model name Impact: Different conversion logic applied
> transparently Code: azure.go:92-114

> [accordion] Version Matching for Deployments
>
> Severity: Low Behavior: Model version differences ignored when
> matching to deployments Impact: gpt-4 and gpt-4-turbo can map to same
> deployment Code: models.go:13-58

## 8. Video Generation

Azure routes video generation to OpenAI's Sora models via the Azure OpenAI-compatible endpoint. All parameters are identical to [OpenAI Video Generation](by-subject/bifrost/providers/bifrost-providers-supported-providers-openai.md).

Supported Operations

| Operation | Supported | Notes |
| - | - | - |
| Generate | ✅ | POST /v1/videos |
| Retrieve | ✅ | GET /v1/videos/{id} |
| Download | ✅ | GET /v1/videos/{id}/content |
| Delete | ✅ | DELETE /v1/videos/{id} |
| List | ✅ | GET /v1/videos |
| Remix | ❌ | Not supported |

## 9. Context Compaction

Context compaction is supported for OpenAI models on Azure. It follows the same request and response format as [OpenAI Context Compaction](by-subject/bifrost/providers/bifrost-providers-supported-providers-openai.md).

Endpoint: POST /openai/v1/responses/compact

Bifrost routes the request to {endpoint}/openai/v1/responses/compact using the configured Azure deployment. Deployment mapping and authentication (API key, Entra ID, or managed identity) are applied automatically, identical to the Responses API.
