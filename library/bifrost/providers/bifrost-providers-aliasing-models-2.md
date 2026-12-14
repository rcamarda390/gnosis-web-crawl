---
title: "Aliasing Models: Configuration (cont. 1)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/aliasing-models.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Aliasing Models: Configuration (cont. 1)."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-aliasing-models.md
  - by-subject/bifrost/providers/bifrost-providers-aliasing-models-3.md
---

# Aliasing Models

> Source: https://docs.getbifrost.ai/providers/aliasing-models.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Aliasing Models: Configuration (cont. 1).

## Configuration (cont. 1)

| Field | Type | Description |
| - | - | - |
| model_id | string | Required. The wire identifier forwarded to the provider — deployment name, inference profile ARN, fine-tune ID, anything. |
| model_name | string | Canonical model name used by pricing and logs. Set this when model_id is opaque (e.g. an Azure deployment ID) so cost attribution still hits the catalog. |
| model_family | enum | Forces the family used for provider routing decisions (request shape, response parsing, etc.). One of: anthropic, openai, mistral, cohere, gemini, gemma, llama, imagen, veo, nova, titan. When unset, the family is auto-detected by substring matching against model_name, model_id, and the alias name. |
| description | string | Free-form note. Surfaced in the UI; not used for routing. |
| region | string / EnvVar | Per-alias region override (Bedrock, SageMaker, Vertex). Falls back to the key-level region when unset. |
| service_tier | enum | Per-alias override of the key's service_tier, sent on chat completions and responses requests in place of any tier the request sets. Takes the same values as the key's service_tier for its provider. Falls back to the key-level tier when unset. |

Provider-specific overrides (only set on aliases whose owning key matches the provider; validation rejects mismatches):

## Configuration (cont. 2)

| Provider | Field | Description |
| - | - | - |
| Azure | api_version | Overrides the api-version query parameter |
| Azure | anthropic_version | Overrides the anthropic-version header for Claude-on-Azure deployments |
| Azure | endpoint | Overrides the key-level Azure endpoint — useful when one credential spans deployments on multiple Azure resources |
| Azure | use_speech_endpoints | Sends the alias's speech and transcription requests to Azure AI Speech instead of Azure OpenAI; overrides the key-level value |
| Azure | use_voice_live_endpoints | Sends the alias's realtime WebSocket sessions to Azure Voice Live instead of Azure OpenAI; overrides the key-level value |
| Vertex | project_id | Per-alias GCP project ID |
| Vertex | project_number | Per-alias GCP project number (required for fine-tuned models) |
| Bedrock | inference_profile_arn | Cross-region inference profile ARN invoked instead of the model ID |
| Replicate | use_deployments_endpoint | Routes the alias through Replicate's deployments endpoint |

## Validation rules

Bifrost rejects an aliases map that violates any of these:

* No empty strings - both the alias name and model_id must be non-empty
* No leading or trailing whitespace on either side
* No duplicate alias names (checked case-insensitively) - "GPT-4o" and "gpt-4o" cannot both be keys in the same map
* Valid patterns - a regex: alias name must compile as RE2, and its model_id and model_name may only reference capture groups the pattern defines (see Pattern aliases)
* No provider mismatch on sub-configs - an Azure-specific override (api_version, endpoint, …) can only appear on an alias whose owning key is an Azure key, and likewise for Vertex / Bedrock / Replicate

## Case-insensitive matching

Alias lookup is case-insensitive. If your map has "GPT-4O": "gpt-4o-2024-11-20" and a request comes in with model: "gpt-4o", it resolves correctly. Aliases are stored as-is but matched without regard to case.
