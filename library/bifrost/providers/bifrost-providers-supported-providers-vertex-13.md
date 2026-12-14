---
title: "Vertex AI: Region Selection"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/vertex.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Vertex AI: Region Selection."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-vertex.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-vertex-12.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-vertex-14.md
---

# Vertex AI

> Source: https://docs.getbifrost.ai/providers/supported-providers/vertex.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Vertex AI: Region Selection.

## Region Selection

The region determines the API endpoint:

| Region | Endpoint | Purpose |
| - | - | - |
| us-central1 | us-central1-aiplatform.googleapis.com | US Central |
| us-west1 | us-west1-aiplatform.googleapis.com | US West |
| eu-west1 | eu-west1-aiplatform.googleapis.com | Europe West |
| global | aiplatform.googleapis.com | Global (no region prefix) |

Availability varies by region. Check [GCP documentation](https://cloud.google.com/vertex-ai/docs/general/locations) for model availability.

### Multi-region-only models

Some models (e.g. Claude Opus 4.7/4.8) are published only on Google's multi-region pool endpoints. When such a model is requested with a single US or Europe region, Bifrost automatically promotes the call to the matching pool endpoint (aiplatform.us.rep.googleapis.com / aiplatform.eu.rep.googleapis.com) and rewrites the locations/ path segment to us / eu. Set force_single_region: true on the Vertex key (or per-deployment) to disable this and keep the exact region you configured — for example when you serve these models from a single region via provisioned throughput. Endpoint rewrites are emitted at debug log level.

## Service Tiers

Gemini requests with service_tier: "priority" or "flex" are sent with the X-Vertex-AI-LLM-Shared-Request-Type header ([Priority PayGo](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/priority-paygo), [Flex PayGo](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/flex-paygo)). The header is sent only when both hold:

| Tier | Regions | Models |
| - | - | - |
| priority | global, us, eu | The datasheet's service_tiers for the model when it lists any; otherwise Google's Priority PayGo list |
| flex | global | The datasheet's service_tiers for the model when it lists any; otherwise Google's Flex PayGo list |

Custom model IDs (all digits) skip the model check, so in a tier's regions they always get the header. When no header is sent, Vertex serves the request on its default path: Standard PayGo, or Provisioned Throughput where the project has it for the model and region. The tier that served the request is returned as service_tier.

The tier comes from the key's or alias's service_tier when either sets one, in place of the request's own; otherwise from the request.

## Streaming

Streaming format depends on model type:

* Gemini models: Standard Gemini streaming with server-sent events
* Anthropic models: Anthropic message streaming format

## 2. Responses API

The Responses API is available for both Anthropic (Claude) and Gemini models on Vertex AI.
