---
title: "Vertex AI: Request Parameters"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/vertex.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Vertex AI: Request Parameters."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-vertex.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-vertex-11.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-vertex-13.md
---

# Vertex AI

> Source: https://docs.getbifrost.ai/providers/supported-providers/vertex.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Vertex AI: Request Parameters.

## Request Parameters

### Core Parameter Mapping

| Parameter | Vertex Handling | Notes |
| - | - | - |
| model | Maps to Vertex model ID | Region-specific endpoint constructed automatically |
| All other params | Model-specific conversion | Converted per underlying provider (Gemini/Anthropic) |

### Key Configuration

The key configuration for Vertex requires Google Cloud credentials:

```json theme={null}
{
  "vertex_key_config": {
    "project_id": "my-gcp-project",
    "region": "us-central1",
    "auth_credentials": "{service-account-json}"
  }
}
```

Configuration Details:

* project_id - GCP project ID (required)
* region - GCP region for API endpoints (required)
  * Examples: us-central1, us-west1, eu-west1, global
* auth_credentials - Service account JSON credentials (optional if using default credentials)
* aws_workload_identity - AWS → GCP Workload Identity Federation block; takes precedence over auth_credentials (see section 4)

### Authentication Methods

1. Service Account JSON (recommended for production)

   ```json theme={null}
   { "auth_credentials": "{full-service-account-json}" }
   ```

2. Application Default Credentials (for local development)
   * Requires GOOGLE_APPLICATION_CREDENTIALS environment variable
   * Leave auth_credentials empty

3. AWS Workload Identity Federation (Bifrost running on AWS)

   ```json theme={null}
   { "aws_workload_identity": { "audience": "//iam.googleapis.com/projects/.../providers/aws" } }
   ```

## Gemini Models

When using Google's Gemini models, Bifrost converts requests to Gemini's API format.

### Parameter Mapping for Gemini

All Gemini-compatible parameters are supported. Special handling includes:

* System prompts: Converted to Gemini's system message format
* Tool usage: Mapped to Gemini's function calling format
* Streaming: Uses Gemini's streaming protocol

Refer to [Gemini documentation](by-subject/bifrost/providers/bifrost-providers-supported-providers-gemini.md) for detailed conversion details.

## Anthropic Models (Claude)

When using Anthropic models through Vertex AI, Bifrost converts requests to Anthropic's message format.

### Parameter Mapping for Anthropic

All Anthropic-standard parameters are supported:

* Reasoning/Thinking: reasoning parameters converted to thinking structure
* System messages: Extracted and placed in separate system field
* Tool message grouping: Consecutive tool messages merged
* API version: Automatically set to vertex-2023-10-16 for Anthropic models

Refer to [Anthropic documentation](by-subject/bifrost/providers/bifrost-providers-supported-providers-anthropic.md) for detailed conversion details.

### Special Notes for Vertex + Anthropic

* Responses API uses special /v1/messages endpoint
* anthropic_version automatically set to vertex-2023-10-16
* Minimum reasoning budget: 1024 tokens
* Model field removed from request (Vertex uses different identification)
* prompt_cache.auto_inject applies to Claude models only. Vertex serves Claude and
  Gemini side by side, and only Claude takes a per-block cache marker; Gemini caches
  through a cachedContent resource instead, so injection is a no-op there. See
  [Prompt caching](by-subject/bifrost/features/bifrost-features-prompt-caching.md).
