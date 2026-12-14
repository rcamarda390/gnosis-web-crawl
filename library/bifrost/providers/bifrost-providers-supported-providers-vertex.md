---
title: "Vertex AI"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/vertex.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Vertex AI."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-vertex-2.md
---

# Vertex AI

> Source: https://docs.getbifrost.ai/providers/supported-providers/vertex.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Vertex AI.

> Google Vertex AI API conversion guide - multi-model support, OAuth2 authentication, project/region configuration

## Overview

Vertex AI is Google's unified ML platform providing access to Google's Gemini models, Anthropic Claude models, and other third-party LLMs through a single API. Bifrost performs conversions including:

* Multi-model support - Unified interface for Gemini, Anthropic, and third-party models
* OAuth2 authentication - Service account credentials with automatic token refresh
* Project and region management - Automatic endpoint construction from GCP project/region
* Model routing - Automatic provider detection (Gemini vs Anthropic) based on model name
* Request conversion - Conversion to underlying provider format (Gemini or Anthropic)
* Embeddings support - Vector generation with task type and truncation options
* Model discovery - Paginated model listing with deployment information
* Realtime - Gemini Live models over WebSocket, translated to OpenAI Realtime events, see Realtime

## Supported Operations

| Operation | Non-Streaming | Streaming | Endpoint |
| - | - | - | - |
| Chat Completions | ✅ | ✅ | /generate |
| Responses API | ✅ | ✅ | /messages |
| Embeddings | ✅ | - | /embeddings |
| Image Generation | ✅ | - | /generateContent or /predict (Imagen) |
| Image Edit | ✅ | - | /generateContent or /predict (Imagen) |
| Video Generation | ✅ | - | /predictLongRunning (Veo models only) |
| Image Variation | ❌ | - | Not supported |
| List Models | ✅ | - | /publishers/{publisher}/models |
| Text Completions | ❌ | ❌ | - |
| Speech (TTS) | ✅ | ✅ (Gemini TTS) | /text:synthesize (Cloud Text-to-Speech), :generateContent (Gemini TTS) |
| Transcriptions (STT) | ❌ | ❌ | - |
| Realtime (Gemini Live) | - | ✅ | /ws/google.cloud.aiplatform.v1beta1.LlmBidiService/BidiGenerateContent (WebSocket) |
| Files | ❌ | ❌ | - |
| Batch | ❌ | ❌ | - |

> [!NOTE]
>
> Unsupported Operations (❌): Text Completions, Transcriptions, Files, and Batch are not supported by Vertex AI. These return UnsupportedOperationError.
>
> Vertex-specific: Endpoints vary by model type. Responses API available for both Gemini and Anthropic models. Speech is served by Cloud Text-to-Speech rather than Vertex AI, see Speech.

## Setup & Configuration

Vertex AI requires Google Cloud project configuration and authentication credentials. Four authentication methods are supported.

> [!NOTE]
>
> The aliases field (mapping model names to fine-tuned model IDs or endpoint
> identifiers) requires v1.5.0-prerelease2 or later. On v1.4.x, use
> deployments inside vertex_key_config instead - see the [v1.5.0 Migration
> Guide](https://docs.getbifrost.ai/migration-guides/v1.5.0.md#breaking-change-9-provider-deployments-removed-migrate-to-aliases)
> for details.
