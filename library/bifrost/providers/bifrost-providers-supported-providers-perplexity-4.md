---
title: "Perplexity: Request Parameters"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/perplexity.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Perplexity: Request Parameters."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-perplexity.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-perplexity-3.md
---

# Perplexity

> Source: https://docs.getbifrost.ai/providers/supported-providers/perplexity.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Perplexity: Request Parameters.

## Request Parameters

### Parameter Mapping

| Parameter | Transformation |
| - | - |
| max_output_tokens | Direct pass-through to max_tokens |
| temperature, top_p | Direct pass-through |
| instructions | Converted to system message (prepended) |
| reasoning.effort | Mapped to reasoning_effort (see Reasoning & Effort) |
| text.format | Passed through as response_format |
| input (string/array) | Converted to messages |

### Extra Parameters

Same Perplexity-specific search and configuration parameters as Chat Completions (see Perplexity-Specific Parameters).

> [tab] Gateway
>
> ```bash theme={null}
> curl -X POST http://localhost:8080/v1/responses \
>   -H "Content-Type: application/json" \
>   -d '{
>     "model": "sonar",
>     "instructions": "You are a helpful assistant with web search capabilities",
>     "input": "What is the latest news in technology?",
>     "search_mode": "news",
>     "return_images": true
>   }'
> ```

> [tab] Go SDK
>
> ```go theme={null}
> resp, err := client.ResponsesRequest(schemas.NewBifrostContext(ctx, schemas.NoDeadline), &schemas.BifrostResponsesRequest{
>     Provider: schemas.Perplexity,
>     Model:    "sonar",
>     Input:    messages,
>     Params: &schemas.ResponsesParameters{
>         Instructions: schemas.Ptr("You are a helpful assistant with web search capabilities"),
>         ExtraParams: map[string]interface{}{
>             "search_mode": "news",
>             "return_images": true,
>         },
>     },
> })
> ```

## Conversion Details

* instructions becomes a system message prepended to input messages
* input (string or array) converted to user message(s)
* Response converted to Responses API format with same search results and extended usage details

## Response Format

Same as Chat Completions with search results, citations, and extended usage tracking preserved.

## Streaming

Responses streaming uses the same OpenAI-compatible streaming as Chat Completions, with results adapted to Responses format.

## 3. Decisions

Perplexity's decider models answer [/v1/decisions](by-subject/bifrost/quickstart/bifrost-quickstart-gateway-decisions.md):

| Model | Notes |
| - | - |
| pplx-decider-v1.1-27b | Current release |
| pplx-decider-v1-27b | Previous release |

Dated snapshots (for example pplx-decider-v1.1-27b-20261006) work too.

```bash theme={null}
curl http://localhost:8080/v1/decisions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "perplexity/pplx-decider-v1.1-27b",
    "input": "Customer message: I was double charged and nobody replied to my two emails.",
    "questions": [
      { "type": "predicate", "name": "is_frustrated", "instructions": "Is the customer frustrated?" }
    ]
  }'
```

Bifrost calls Perplexity's POST /v1/decisions, which uses TypeSafe's System One format, so questions are converted as on [TypeSafe](by-subject/bifrost/providers/bifrost-providers-supported-providers-typesafe.md). Differences from TypeSafe:

* Images are supported. input_image parts are sent in order with the message text. Perplexity decides which URLs it accepts; a remote URL it cannot fetch returns its own 400.
* Score questions take 1-10 levels (TypeSafe needs at least 2).
* The response id comes from Perplexity's x-request-id header.

A model Perplexity does not serve returns Perplexity's own error. A [router](by-subject/bifrost/features/bifrost-features-routers.md) can use these models as its classifier; it starts on pplx-decider-latest.
