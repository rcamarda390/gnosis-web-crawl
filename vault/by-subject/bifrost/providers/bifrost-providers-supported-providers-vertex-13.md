---
title: "Vertex AI: Caveats"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/vertex.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Vertex AI: Caveats."
relates_to: ["bifrost-providers-supported-providers-vertex", "bifrost-providers-supported-providers-vertex-12"]
---

# Vertex AI

> Source: https://docs.getbifrost.ai/providers/supported-providers/vertex.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Vertex AI: Caveats.

## Caveats

<Accordion title="Project ID and Region Required">
  **Severity**: High **Behavior**: Both project\_id and region required for all
  operations **Impact**: Request fails without valid GCP project/region
  configuration **Code**: `vertex.go:127-138`
</Accordion>

<Accordion title="OAuth2 Token Management">
  **Severity**: Medium **Behavior**: Tokens cached and automatically refreshed
  when expired **Impact**: First request slightly slower due to auth; cached for
  subsequent requests **Code**: `vertex.go:34-55`
</Accordion>

<Accordion title="Anthropic Model Detection">
  **Severity**: Medium **Behavior**: Automatic detection of Anthropic vs Gemini
  models **Impact**: Different conversion logic applied transparently **Code**:
  `vertex.go` chat/responses endpoints
</Accordion>

<Accordion title="Model-Specific Responses API Handling">
  **Severity**: Low **Behavior**: Responses API automatically routes to
  Anthropic or Gemini implementation based on model **Impact**: Different
  conversion logic applied transparently per model **Code**:
  `vertex.go:836-1080`
</Accordion>

<Accordion title="Anthropic Version Lock">
  **Severity**: Low **Behavior**: `anthropic_version` always set to
  `vertex-2023-10-16` for Claude **Impact**: Cannot override Anthropic version
  for Claude on Vertex **Code**: `utils.go:33, 71`
</Accordion>

<Accordion title="Embeddings Precision Preservation">
  **Severity**: Low **Behavior**: Vertex returns float64 embeddings, and Bifrost
  preserves that precision in normalized embedding responses **Impact**: No
  precision loss in the `/v1/embeddings` response path **Code**:
  `embedding.go:84-91`
</Accordion>

## Caveats (cont. 1)

<Accordion title="List Models API Returns Only Custom Models">
  **Severity**: High **Behavior**: Vertex AI's List Models API only returns
  custom fine-tuned models, NOT foundation models **Impact**: Bifrost performs
  three-pass discovery to include foundation models from aliases and the
  key-level `models` allowlist **Why**: This is a Vertex AI API limitation -
  foundation models must be explicitly configured **Code**: `models.go:76-217`
</Accordion>

***

## Configuration

**HTTP Settings**: OAuth2 authentication with automatic token refresh | Region-specific endpoints | Max Connections 5000 | Max Idle 60 seconds

**Scope**: `https://www.googleapis.com/auth/cloud-platform`

**Endpoint Format**: `https://{region}-aiplatform.googleapis.com/v1/projects/{project}/locations/{region}/{resource}`

**Note**: For `global` region, endpoint is `https://aiplatform.googleapis.com/v1/projects/{project}/locations/global/{resource}`

## Video Generation

Vertex AI routes video generation through Gemini's Veo models using the `predictLongRunning` endpoint. All parameters are identical to [Gemini Video Generation](/providers/supported-providers/gemini#video-generation).

<Note>
  Only Veo models are supported (e.g., `veo-2.0-generate-001`). Passing a
  non-Veo model name returns a configuration error.
</Note>

**Supported Operations**

| Operation | Supported | Notes |
| - | - | - |
| Generate | ✅ | `POST /v1/videos` |
| Retrieve | ✅ | `GET /v1/videos/{id}` |
| Download | ✅ | `GET /v1/videos/{id}/content` |
| Delete | ❌ | Not supported |
| List | ❌ | Not supported |
| Remix | ❌ | Not supported |

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
