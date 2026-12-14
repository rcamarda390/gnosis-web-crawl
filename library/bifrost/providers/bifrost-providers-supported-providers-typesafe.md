---
title: "TypeSafe"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/typesafe.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use TypeSafe."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-typesafe-2.md
---

# TypeSafe

> Source: https://docs.getbifrost.ai/providers/supported-providers/typesafe.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use TypeSafe.

> TypeSafe API conversion guide - jev judgment models, decisions endpoint, question types, and model management

## Overview

TypeSafe is a specialized decision provider serving the jev family of System One judgment models. A decision request carries a state (what to evaluate) and a map of named questions; the response carries one typed answer per question. Bifrost performs conversions including:

* Model ID mapping - Uses provider model identifier directly (jev-1.13.0, jev-1.14.0, jev-latest, jev-preview)
* Question conversion - Maps Bifrost question types (predicate, choice, score, box) to TypeSafe's native System One types (noul, choice, score, box), and choices and levels to its criteria
* Images - Images placed by reference in the state, instructions, or criteria reach TypeSafe as its assets, as base64 JSON or multipart, with the TypeSafe-Danger-Zone-Images header added for you
* Answer normalization - Native noul/choice/score value fields normalize to a unified value, with confidence, probabilities, and legend metadata preserved
* Usage normalization - input_tokens/output_tokens map to Bifrost's prompt_tokens/completion_tokens (TypeSafe bills input tokens only)
* SDK-faithful validation - Unsupported kinds and malformed criteria are rejected locally with a 400; everything the official SDK types allow (null state, optional instructions, null descriptions, extra top-level fields) is forwarded so the endpoint gives its own verdict

## Supported Operations

| Operation | Non-Streaming | Streaming | Endpoint |
| - | - | - | - |
| Decisions | ✅ | - | /v1/decisions |
| List Models | ✅ | - | /v1/models |
| Chat Completions | ❌ | ❌ | - |
| Responses API | ❌ | ❌ | - |
| Text Completions | ❌ | ❌ | - |
| Embeddings | ❌ | ❌ | - |

> [!NOTE]
>
> Unsupported Operations (❌): Chat Completions, Responses API, Text Completions, Embeddings, and every other operation return UnsupportedOperationError - TypeSafe serves judgment models only.
>
> Model listing: Bifrost calls the endpoint's native GET /v1/models. Against api.typesafe.ai the live listing (aliases) is merged with the pinned versioned jev entries, and the pinned catalog stands in when the call fails; a custom base_url serves its own catalog as-is. Pricing and context length still come from the model datasheet.

## Setup & Configuration

Configure TypeSafe as a provider with a bearer API key:

```json theme={null}
{
  "providers": {
    "typesafe": {
      "keys": [
        {
          "name": "TypeSafe API Key",
          "value": "env.TYPESAFE_API_KEY",
          "weight": 1,
          "models": ["*"]
        }
      ]
    }
  }
}
```
