---
title: "Azure: Caveats"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/azure.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Azure: Caveats."
relates_to: ["bifrost-providers-supported-providers-azure", "bifrost-providers-supported-providers-azure-9"]
---

# Azure

> Source: https://docs.getbifrost.ai/providers/supported-providers/azure.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Azure: Caveats.

## Caveats

<Accordion title="Deployment ID Required">
  **Severity**: High **Behavior**: Model names must map to Azure deployment IDs
  **Impact**: Request fails without valid deployment mapping **Code**:
  `azure.go:145-200`
</Accordion>

<Accordion title="Model Provider Detection">
  **Severity**: Medium **Behavior**: Automatic detection of OpenAI vs Anthropic
  based on model name **Impact**: Different conversion logic applied
  transparently **Code**: `azure.go:92-114`
</Accordion>

<Accordion title="Version Matching for Deployments">
  **Severity**: Low **Behavior**: Model version differences ignored when
  matching to deployments **Impact**: `gpt-4` and `gpt-4-turbo` can map to same
  deployment **Code**: `models.go:13-58`
</Accordion>

***

## 8. Video Generation

Azure routes video generation to OpenAI's Sora models via the Azure OpenAI-compatible endpoint. All parameters are identical to [OpenAI Video Generation](/providers/supported-providers/openai#video-generation).

**Supported Operations**

| Operation | Supported | Notes |
| - | - | - |
| Generate | ✅ | `POST /v1/videos` |
| Retrieve | ✅ | `GET /v1/videos/{id}` |
| Download | ✅ | `GET /v1/videos/{id}/content` |
| Delete | ✅ | `DELETE /v1/videos/{id}` |
| List | ✅ | `GET /v1/videos` |
| Remix | ❌ | Not supported |

***

## 9. Context Compaction

Context compaction is supported for OpenAI models on Azure. It follows the same request and response format as [OpenAI Context Compaction](/providers/supported-providers/openai#14-context-compaction).

**Endpoint**: `POST /openai/v1/responses/compact`

Bifrost routes the request to `{endpoint}/openai/v1/responses/compact` using the configured Azure deployment. Deployment mapping and authentication (API key, Entra ID, or managed identity) are applied automatically, identical to the Responses API.

***

## Configuration

**HTTP Settings**: Max Connections 5000 | Max Idle 60 seconds

**Endpoint Format**: `https://{resource-name}.openai.azure.com/openai/v1/{path}`

**Note**: Bifrost uses the Azure OpenAI v1 API. No `api-version` query parameter is needed.

## Setup & Configuration

See the [Setup & Configuration](#setup--configuration) section at the top of this page for authentication instructions and full configuration examples.

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
