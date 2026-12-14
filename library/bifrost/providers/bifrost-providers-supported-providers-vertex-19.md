---
title: "Vertex AI: Caveats"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/vertex.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Vertex AI: Caveats."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-vertex.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-vertex-18.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-vertex-20.md
---

# Vertex AI

> Source: https://docs.getbifrost.ai/providers/supported-providers/vertex.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Vertex AI: Caveats.

## Caveats

> [accordion] Project ID and Region Required
>
> Severity: High Behavior: Both project\_id and region required for all
> operations Impact: Request fails without valid GCP project/region
> configuration Code: vertex.go:127-138

> [accordion] OAuth2 Token Management
>
> Severity: Medium Behavior: Tokens cached and automatically refreshed
> when expired Impact: First request slightly slower due to auth; cached for
> subsequent requests Code: vertex.go:34-55

> [accordion] Anthropic Model Detection
>
> Severity: Medium Behavior: Automatic detection of Anthropic vs Gemini
> models Impact: Different conversion logic applied transparently Code:
> vertex.go chat/responses endpoints

> [accordion] Model-Specific Responses API Handling
>
> Severity: Low Behavior: Responses API automatically routes to
> Anthropic or Gemini implementation based on model Impact: Different
> conversion logic applied transparently per model Code:
> vertex.go:836-1080

> [accordion] Anthropic Version Lock
>
> Severity: Low Behavior: anthropic_version always set to
> vertex-2023-10-16 for Claude Impact: Cannot override Anthropic version
> for Claude on Vertex Code: utils.go:33, 71

> [accordion] Embeddings Precision Preservation
>
> Severity: Low Behavior: Vertex returns float64 embeddings, and Bifrost
> preserves that precision in normalized embedding responses Impact: No
> precision loss in the /v1/embeddings response path Code:
> embedding.go:84-91

> [accordion] List Models Needs OAuth Credentials
>
> Severity: Medium Behavior: Model Garden listing rejects API keys
> Impact: A key with only an API key lists its aliases and exact models
> entries, so its regex: entries list no catalog models Code:
> vertex.go listModelsByKey

## Configuration

HTTP Settings: OAuth2 authentication with automatic token refresh | Region-specific endpoints | Max Connections 5000 | Max Idle 60 seconds

Scope: https://www.googleapis.com/auth/cloud-platform

Endpoint Format: https://{region}-aiplatform.googleapis.com/v1/projects/{project}/locations/{region}/{resource}

Note: For global region, endpoint is https://aiplatform.googleapis.com/v1/projects/{project}/locations/global/{resource}

## Video Generation

Vertex AI routes video generation through Gemini's Veo models using the predictLongRunning endpoint. All parameters are identical to [Gemini Video Generation](by-subject/bifrost/providers/bifrost-providers-supported-providers-gemini.md).

> [!NOTE]
>
> Only Veo models are supported (e.g., veo-2.0-generate-001). Passing a
> non-Veo model name returns a configuration error.

Supported Operations

| Operation | Supported | Notes |
| - | - | - |
| Generate | ✅ | POST /v1/videos |
| Retrieve | ✅ | GET /v1/videos/{id} |
| Download | ✅ | GET /v1/videos/{id}/content |
| Delete | ❌ | Not supported |
| List | ❌ | Not supported |
| Remix | ❌ | Not supported |
