---
title: "SGLang: 2. Responses API"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/sgl.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use SGLang: 2. Responses API."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-sgl.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-sgl-2.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-sgl-4.md
---

# SGLang

> Source: https://docs.getbifrost.ai/providers/supported-providers/sgl.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use SGLang: 2. Responses API.

## 2. Responses API

By default, Responses fall back to Chat Completions with format conversion:

```
ResponsesRequest → ChatRequest → Response conversion
```

Same parameter support as Chat Completions.

With use_anthropic_endpoints enabled on the key or alias, Responses skip that fallback and are converted to the Anthropic Messages format, then sent natively to /v1/messages. See Anthropic-Compatible Endpoints.

## 3. Text Completions

SGL supports legacy text completion format:

| Parameter | Mapping |
| - | - |
| prompt | Direct pass-through |
| max_tokens | max\_tokens |
| temperature, top_p | Direct pass-through |
| frequency_penalty, presence_penalty | Supported |

## 4. Embeddings

SGL supports text embeddings for vector generation:

| Parameter | Notes |
| - | - |
| input | Text or array of texts |
| model | Embedding model name |
| encoding_format | "float" or "base64" |
| dimensions | Model-specific dimension count |

Response returns embedding vectors with usage information.

## 5. List Models

Lists available models from SGL server with capabilities.

## Decisions

SGLang serves [decision models](by-subject/bifrost/quickstart/bifrost-quickstart-gateway-decisions.md) on POST /v1/systemone, TypeSafe's System One API, from v0.5.21, with Clef, Kev and PPLX-Decider checkpoints added in later builds. Every model the server loads is sent there: Cloudflare/clef-flash and Cloudflare/clef, jaredpalmer/kev-* and perplexity-ai/pplx-decider-* need no flag, and a chat model answers through next-token reads when its answer labels are single tokens.

```bash theme={null}
curl http://localhost:8080/v1/decisions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "sgl/clef-flash",
    "input": "Customer message: I was double charged and nobody replied to my two emails.",
    "questions": [
      { "type": "predicate", "name": "is_frustrated", "instructions": "Is the customer frustrated?" }
    ]
  }'
```

Questions and input are converted as on [TypeSafe](by-subject/bifrost/providers/bifrost-providers-supported-providers-typesafe.md). SGLang-specific behavior:

## Decisions (cont. 1)

* Limits are TypeSafe's: 1 to 255 options and 1 to 10 levels. A violation comes back as SGLang's 422 with the field it names (questions.urgency.score.criteria: List should have at most 10 items).
* Images need SGLang v0.5.22 or later. input_image parts are sent in SGLang's top-level images array, which every question shares; Clef reads them. v0.5.21 serves /v1/systemone but ignores that array, so the model answers without the image. An https URL is fetched by the server, and a fetch failure is SGLang's 400. Images sent by reference (TypeSafe assets) are rejected by Bifrost with a 400, because SGLang would ignore them and answer without the image.
* An empty input is rejected by Bifrost with a 400; SGLang would answer it with a 422.
* Confidence follows TypeSafe's formulas but is not calibrated. Label-scored models add x_label_mass to each answer, which is kept in the raw response.
* Any model name is accepted by SGLang, including jev-latest; the response carries the served model. temperature is a 422 on this route.
* Server flags: do not pass --chat-template or --skip-tokenizer-init with a decision checkpoint; Kev runs at TP=1. A key's sgl_key_config.url wins over network_config.base_url.

Decisions are never emulated on SGLang: with convert_decision_to_responses on, requests still go to /v1/systemone. SGLang's own /v1/decisions route uses a different request shape and is not used.

## Unsupported Features

| Feature | Reason |
| - | - |
| Speech/TTS | Not offered by SGL API |
| Transcription/STT | Not offered by SGL API |
| Batch Operations | Not offered by SGL API |
| File Management | Not offered by SGL API |

> [!NOTE]
>
> SGL requires BaseURL configuration pointing to your SGL instance (e.g., http://localhost:8000 for local, https://sgl.example.com for remote).
