---
title: "Vertex AI"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/vertex.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Vertex AI."
relates_to: ["bifrost-providers-supported-providers-vertex-2"]
---

# Vertex AI

> Source: https://docs.getbifrost.ai/providers/supported-providers/vertex.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Vertex AI.

> Google Vertex AI API conversion guide - multi-model support, OAuth2 authentication, project/region configuration

## Overview

Vertex AI is Google's unified ML platform providing access to Google's Gemini models, Anthropic Claude models, and other third-party LLMs through a single API. Bifrost performs conversions including:

* **Multi-model support** - Unified interface for Gemini, Anthropic, and third-party models
* **OAuth2 authentication** - Service account credentials with automatic token refresh
* **Project and region management** - Automatic endpoint construction from GCP project/region
* **Model routing** - Automatic provider detection (Gemini vs Anthropic) based on model name
* **Request conversion** - Conversion to underlying provider format (Gemini or Anthropic)
* **Embeddings support** - Vector generation with task type and truncation options
* **Model discovery** - Paginated model listing with deployment information

### Supported Operations

| Operation | Non-Streaming | Streaming | Endpoint |
| - | - | - | - |
| Chat Completions | ✅ | ✅ | `/generate` |
| Responses API | ✅ | ✅ | `/messages` |
| Embeddings | ✅ | - | `/embeddings` |
| Image Generation | ✅ | - | `/generateContent` or `/predict` (Imagen) |
| Image Edit | ✅ | - | `/generateContent` or `/predict` (Imagen) |
| Video Generation | ✅ | - | `/predictLongRunning` (Veo models only) |
| Image Variation | ❌ | - | Not supported |
| List Models | ✅ | - | `/models` |
| Text Completions | ❌ | ❌ | - |
| Speech (TTS) | ❌ | ❌ | - |
| Transcriptions (STT) | ❌ | ❌ | - |
| Files | ❌ | ❌ | - |
| Batch | ❌ | ❌ | - |

<Note>
  **Unsupported Operations** (❌): Text Completions, Speech, Transcriptions, Files, and Batch are not supported by Vertex AI. These return `UnsupportedOperationError`.

  **Vertex-specific**: Endpoints vary by model type. Responses API available for both Gemini and Anthropic models.
</Note>

***

## Setup & Configuration

Vertex AI requires Google Cloud project configuration and authentication credentials. Three authentication methods are supported.

<Note>
  The `aliases` field (mapping model names to fine-tuned model IDs or endpoint
  identifiers) requires **v1.5.0-prerelease2 or later**. On v1.4.x, use
  `deployments` inside `vertex_key_config` instead - see the [v1.5.0 Migration
  Guide](/migration-guides/v1.5.0#breaking-change-9-provider-deployments-removed-migrate-to-aliases)
  for details.
</Note>

## 1. Service Account JSON (Recommended for Production)

Provide a credential JSON string in `auth_credentials`. The JSON must contain a `type` field. Supported types: `service_account` (most common), `impersonated_service_account`, `authorized_user`, `external_account`, `external_account_authorized_user`.

<Tabs>
  <Tab title="Web UI">
    <Frame>
      <img src="https://mintcdn.com/bifrost/yMrf9PoN6zx_eXsX/media/ui-vertex-service-account-auth-setup.png?fit=max&auto=format&n=yMrf9PoN6zx_eXsX&q=85&s=cd1cd5c52d5e10bd9c2393b42bb1b105" alt="Google Vertex AI Service Account (JSON) authentication setup in the Bifrost Web UI showing Project ID, Region, and Auth Credentials fields" width="3492" height="2366" data-path="media/ui-vertex-service-account-auth-setup.png" />
    </Frame>

    1. Navigate to **"Model Providers"** → **"Configurations"** → **"Google Vertex"**
    2. Click **"Add Key"** (or edit an existing key)
    3. Under **Authentication Method**, select **"Service Account (JSON)"**
    4. Set **Project ID**: Your Google Cloud project ID
    5. Set **Project Number** (Required only for fine-tuned models): Your GCP project number; leave blank for standard models
    6. Set **Region**: e.g., `us-central1`
    7. Set **Auth Credentials**: Paste your service account JSON or reference an env var (e.g., `env.VERTEX_CREDENTIALS`)
    8. Configure **Aliases**: Map model names to fine-tuned model IDs (if using fine-tuned models)
    9. Save
  </Tab>
