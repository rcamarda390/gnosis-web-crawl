---
title: "Azure"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/azure.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Azure."
relates_to: ["bifrost-providers-supported-providers-azure-2"]
---

# Azure

> Source: https://docs.getbifrost.ai/providers/supported-providers/azure.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Azure.

> Azure OpenAI Service API conversion guide - deployment management, authentication, multi-model support

## Overview

Azure is a cloud provider offering access to OpenAI and Anthropic models through the Azure OpenAI Service. Bifrost performs conversions including:

* **Deployment mapping** - Model identifiers mapped to Azure deployment IDs with version handling
* **Authentication modes** - API key, Entra ID (Service Principal), or Managed Identity (DefaultAzureCredential) with
  automatic environment detection
* **Model routing** - Automatic provider detection (OpenAI vs Anthropic) based on deployment
* **v1 API** - Uses `/openai/v1/` endpoints for all operations except transcription, which uses the classic `/openai/deployments/{model}/audio/transcriptions?api-version=...` path as the v1 equivalent is not yet available
* **Custom endpoints** - Full control over Azure endpoint configuration
* **Multi-model support** - Unified interface for OpenAI, Anthropic (via Azure), and Gemini models
* **Request/response pass-through** - Support for raw request/response bodies for advanced use cases

### Supported Operations

| Operation | Non-Streaming | Streaming | Endpoint |
| - | - | - | - |
| Chat Completions | ✅ | ✅ | `/openai/v1/chat/completions` |
| Responses API | ✅ | ✅ | `/openai/v1/responses` |
| Embeddings | ✅ | - | `/openai/v1/embeddings` |
| Files | ✅ | - | `/openai/v1/files` |
| List Models | ✅ | - | `/openai/v1/models` |
| Image Generation | ✅ | ✅ | `/openai/v1/images/generations` |
| Image Edit | ✅ | ✅ | `/openai/v1/images/edits` |
| Video Generation | ✅ | - | `/openai/v1/videos` |
| Context Compaction | ✅ | - | `/openai/v1/responses/compact` |
| Image Variation | ❌ | ❌ | - |
| Batch | ❌ | ❌ | - |
| Text Completions | ❌ | ❌ | - |
| Speech (TTS) | ❌ | ❌ | - |

<Note>
  **Azure-specific**: Batch operations and Text Completions are not supported by
  Azure OpenAI Service. Responses API is available for both OpenAI and Anthropic models.
</Note>

***

## Setup & Configuration

Azure requires an endpoint URL, deployment mappings, and authentication configuration. Three authentication methods are supported.

<Note>
  The `aliases` field (mapping model names to Azure deployment IDs) requires
  **v1.5.0-prerelease2 or later**. On v1.4.x, use `deployments` inside
  `azure_key_config` instead - see the [v1.5.0 Migration
  Guide](/migration-guides/v1.5.0#breaking-change-9-provider-deployments-removed-migrate-to-aliases)
  for details.
</Note>
