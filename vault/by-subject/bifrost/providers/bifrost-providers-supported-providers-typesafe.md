---
title: "TypeSafe"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/typesafe.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use TypeSafe."
relates_to: ["bifrost-providers-supported-providers-typesafe-2"]
---

# TypeSafe

> Source: https://docs.getbifrost.ai/providers/supported-providers/typesafe.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use TypeSafe.

> TypeSafe API conversion guide - jev judgment models, decisions endpoint, question types, and model management

## Overview

TypeSafe is a specialized decision provider serving the jev family of System One judgment models. A decision request carries a `state` (what to evaluate) and a map of named `questions`; the response carries one typed answer per question. Bifrost performs conversions including:

* **Model ID mapping** - Uses provider model identifier directly (`jev-1.13.0`, `jev-latest`, `jev-preview`)
* **Question conversion** - Maps Bifrost decision kinds (`noul`, `choice`, `score`) to TypeSafe's native System One question types 1:1
* **Answer normalization** - Native `noul`/`choice`/`score` value fields normalize to a unified `value`, with `confidence`, `probabilities`, and `legend` metadata preserved
* **Usage normalization** - `input_tokens`/`output_tokens` map to Bifrost's `prompt_tokens`/`completion_tokens` (TypeSafe bills input tokens only)
* **Strict validation** - Unsupported kinds, missing instructions, and malformed criteria are rejected locally with a 400 rather than silently approximated

### Supported Operations

| Operation | Non-Streaming | Streaming | Endpoint |
| - | - | - | - |
| Decisions | ✅ | - | `/v1/decisions` |
| List Models | ✅ | - | `/v1/models` |
| Chat Completions | ❌ | ❌ | - |
| Responses API | ❌ | ❌ | - |
| Text Completions | ❌ | ❌ | - |
| Embeddings | ❌ | ❌ | - |

<Note>
  **Unsupported Operations** (❌): Chat Completions, Responses API, Text Completions, Embeddings, and every other operation return `UnsupportedOperationError` - TypeSafe serves judgment models only.

  **Model listing**: TypeSafe documents no upstream models endpoint. Bifrost serves the jev catalog from its model datasheet, including pricing and context length.
</Note>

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

## Decisions API

`POST /v1/decisions` evaluates state against named questions. Each question has a `kind`, `instructions` (string or structured data), and kind-specific `criteria`:

| Kind | Answer value | Criteria |
| - | - | - |
| `noul` | Probability between 0 and 1 | Optional `true`/`false` descriptions |
| `choice` | One option string | Required map of option to description (max 255) |
| `score` | Numeric rubric score, including fractions | Required ordered array of 2-10 level descriptions |

```bash theme={null}
curl http://localhost:8080/v1/decisions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "typesafe/jev-1.13.0",
    "state": "Customer message: I was double charged and nobody replied. I want a refund today.",
    "questions": {
      "is_frustrated": { "kind": "noul", "instructions": "Is the customer frustrated?" },
      "category": {
        "kind": "choice",
        "instructions": "Pick the ticket category",
        "criteria": { "billing": "charges and refunds", "bug": "product defects", "other": "anything else" }
      },
      "urgency": {
        "kind": "score",
        "instructions": "Rate how urgently this needs a human reply",
        "criteria": ["can wait a week", "should be answered soon", "needs a reply today"]
      }
    }
  }'
```

Response:

```json theme={null}
{
  "model": "jev-1.13.0",
  "answers": {
    "is_frustrated": { "kind": "noul", "value": 0.98 },
    "category": {
      "kind": "choice",
      "value": "billing",
      "confidence": 1,
      "probabilities": { "billing": 1, "bug": 0, "other": 0 }
    },
    "urgency": {
      "kind": "score",
      "value": 2,
      "confidence": 1,
      "probabilities": { "0": 0, "1": 0, "2": 1 },
      "legend": { "0": "can wait a week", "1": "should be answered soon", "2": "needs a reply today" }
    }
  },
  "usage": { "prompt_tokens": 437, "completion_tokens": 72, "total_tokens": 509 }
}
```

## Field Mapping Reference

Complete mapping between Bifrost's `/v1/decisions` contract and TypeSafe's native `/v1/systemone` API.
