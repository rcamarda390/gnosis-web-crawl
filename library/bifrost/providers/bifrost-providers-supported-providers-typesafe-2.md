---
title: "TypeSafe: Custom TypeSafe Providers"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/typesafe.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use TypeSafe: Custom TypeSafe Providers."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-typesafe.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-typesafe-3.md
---

# TypeSafe

> Source: https://docs.getbifrost.ai/providers/supported-providers/typesafe.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use TypeSafe: Custom TypeSafe Providers.

## Custom TypeSafe Providers

A custom provider can use typesafe as its base_provider_type, for example to reach a second TypeSafe endpoint with its own keys alongside the standard typesafe provider:

```json theme={null}
{
  "providers": {
    "typesafe-eu": {
      "keys": [
        {
          "name": "TypeSafe EU Key",
          "value": "env.TYPESAFE_EU_API_KEY",
          "weight": 1,
          "models": ["*"]
        }
      ],
      "network_config": {
        "base_url": "https://typesafe-eu.example.com"
      },
      "custom_provider_config": {
        "base_provider_type": "typesafe",
        "allowed_requests": {
          "list_models": true,
          "decisions": true
        }
      }
    }
  }
}
```

The custom provider is addressed by its own name: typesafe-eu/jev-latest on /v1/decisions, and on the native /typesafe/v1/systemone route. Responses, logs, and key selection report typesafe-eu. It supports the usual custom provider options:

* allowed_requests - set decisions (and list_models) to true. When allowed_requests is present, an operation that is not listed is refused with unsupported_operation.
* request_path_overrides - decisions and list_models accept a path on base_url or a full URL in place of /v1/systemone and /v1/models.
* is_key_less - for endpoints that need no bearer token.

To list a custom provider's models on the native /typesafe/v1/models route, send x-bf-model-provider: typesafe-eu. Model names come back bare (jev-latest), as on the standard provider. The pinned jev catalog is only merged in when no base_url is set.

To run Laya or Nimble on your own infrastructure this way, follow [Self-Hosted Decision Models](by-subject/bifrost/providers/bifrost-providers-self-hosted-decision-models.md), which covers model listing, allowed models, pricing, and the settings that otherwise make the provider look broken.

## Decisions API

POST /v1/decisions asks a list of questions about an input. Each question has a type, optional name, instructions (string or structured data), and type-specific details:

| Type | TypeSafe kind | Answer | Details |
| - | - | - | - |
| predicate | noul | probability between 0 and 1 | Optional criteria: true/false descriptions |
| choice | choice | choice: one of the values | Required choices (max 255) |
| score | score | score: rubric score, including fractions | Required ordered levels (2-10 on TypeSafe) |
| box | box | box: top, bottom, left, right edges, each a fraction from 0 to 1 of the image, measured from its top-left | instructions only; needs Jev 1.14 (see Images and Box) |

```bash theme={null}
curl http://localhost:8080/v1/decisions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "typesafe/jev-1.13.0",
    "input": "Customer message: I was double charged and nobody replied. I want a refund today.",
    "questions": [
      { "type": "predicate", "name": "is_frustrated", "instructions": "Is the customer frustrated?" },
      {
        "type": "choice",
        "name": "category",
        "instructions": "Pick the ticket category",
        "choices": [
          { "value": "billing", "description": "charges and refunds" },
          { "value": "bug", "description": "product defects" },
          { "value": "other", "description": "anything else" }
        ]
      },
      {
        "type": "score",
        "name": "urgency",
        "instructions": "Rate how urgently this needs a human reply",
        "levels": [
          { "label": "0", "description": "can wait a week" },
          { "label": "1", "description": "should be answered soon" },
          { "label": "2", "description": "needs a reply today" }
        ]
      }
    ]
  }'
```

## Decisions API (cont. 1)

The response lists one answer per question, in order. The earlier map-form body (state plus questions keyed by name, with kind and criteria) is still served and answered in the map form; see [Decisions](by-subject/bifrost/quickstart/bifrost-quickstart-gateway-decisions.md).
