---
title: "Baseten: 5. Image Generation"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/baseten.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Baseten: 5. Image Generation."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-baseten.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-baseten-3.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-baseten-5.md
---

# Baseten

> Source: https://docs.getbifrost.ai/providers/supported-providers/baseten.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Baseten: 5. Image Generation.

## 5. Image Generation

Baseten's image recipes, such as FLUX.2, Krea 2 Turbo and Qwen-Image, run on the SGLang diffusion stack and serve OpenAI's /images/generations, so /v1/images/generations works against an alias with deployment_url.

```json theme={null}
{
  "providers": {
    "baseten": {
      "keys": [
        {
          "name": "baseten-key-1",
          "value": "env.BASETEN_API_KEY",
          "models": ["*"],
          "weight": 1.0,
          "aliases": {
            "my-flux": {
              "model_id": "black-forest-labs/FLUX.2-dev",
              "model_name": "black-forest-labs/FLUX.2-dev",
              "deployment_url": "https://model-def456.api.baseten.co/environments/production/sync/v1"
            }
          }
        }
      ]
    }
  }
}
```

```bash theme={null}
curl -X POST http://localhost:8080/v1/images/generations \
  -H "Content-Type: application/json" \
  -d '{
    "model": "baseten/my-flux",
    "prompt": "A lighthouse at dusk",
    "size": "1024x1024",
    "response_format": "b64_json"
  }'
```

Images come back as base64 in data[].b64_json. The deployments can't return image URLs, so when a request sets no response_format, Bifrost sends b64_json instead of leaving OpenAI's url default in place. Streaming, edits and variations aren't supported, because the deployments don't serve those routes. A request for a model without a deployment_url, including any Model APIs model, fails before reaching Baseten.

## Using the /predict URL from the dashboard

The Baseten dashboard shows each deployment's /predict URL, for example https://model-def456.api.baseten.co/environments/production/predict. You can use it as deployment_url for image generation. Bifrost posts the same OpenAI image body to that URL as given, without appending /images/generations:

* FLUX.2, Krea 2 Turbo and Qwen-Image map /predict to their /v1/images/generations route, so they behave as with the /sync/v1 URL.
* FLUX.1 dev and schnell are packaged as a Truss that only serves /predict. It reads prompt, seed and num_inference_steps from the body, ignores the other fields, and returns one base64 image. size has no effect, so pass width and height as extra params with x-bf-passthrough-extra-params: true for anything other than 1024x1024.

Bifrost reads both reply shapes, the Truss's {"data": "<base64>"} and OpenAI's data[].b64_json, into data[].b64_json. A reply with no image fails rather than returning an empty list. A custom Truss with a different request or reply shape isn't supported.

A /predict URL only works for image generation. Chat, embeddings and transcription against that alias fail before any call, with an error that asks for the deployment's /sync/v1 URL.

## 6. Decisions

Baseten's decision models answer [/v1/decisions](by-subject/bifrost/quickstart/bifrost-quickstart-gateway-decisions.md) through Model APIs' System One endpoint, /systemone. They classify, route and score an input with typed answers instead of generated text.

| Model | Slug | Context limit |
| - | - | - |
| joey-1 | decision-models/baseten-joey-2b-latest | 16,384 tokens |
| elephant-1 | decision-models/baseten-elephant-9b-latest | 16,384 tokens |
| mammoth-1 | decision-models/baseten-mammoth-27b-latest | 16,384 tokens |

```bash theme={null}
curl -X POST http://localhost:8080/v1/decisions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "baseten/decision-models/baseten-joey-2b-latest",
    "input": "I was charged twice. Refund me today or I cancel.",
    "questions": [
      {"type": "predicate", "name": "wants_refund", "instructions": "Is the customer asking for a refund?"},
      {"type": "choice", "name": "route", "choices": [
        {"value": "billing", "description": "Payments and refunds"},
        {"value": "technical_support", "description": "Software defects"}
      ]}
    ]
  }'
```

How Bifrost maps the request:
