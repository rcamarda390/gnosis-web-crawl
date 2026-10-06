---
title: "Perplexity: Request Parameters"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/perplexity.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Perplexity: Request Parameters."
relates_to: ["bifrost-providers-supported-providers-perplexity", "bifrost-providers-supported-providers-perplexity-3"]
---

# Perplexity

> Source: https://docs.getbifrost.ai/providers/supported-providers/perplexity.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Perplexity: Request Parameters.

## Request Parameters

### Parameter Mapping

| Parameter | Transformation |
| - | - |
| `max_output_tokens` | Direct pass-through to `max_tokens` |
| `temperature`, `top_p` | Direct pass-through |
| `instructions` | Converted to system message (prepended) |
| `reasoning.effort` | Mapped to `reasoning_effort` (see [Reasoning & Effort](#reasoning--effort)) |
| `text.format` | Passed through as `response_format` |
| `input` (string/array) | Converted to messages |

### Extra Parameters

Same Perplexity-specific search and configuration parameters as Chat Completions (see [Perplexity-Specific Parameters](#perplexity-specific-parameters)).

<Tabs>
  <Tab title="Gateway">
    ```bash theme={null}
    curl -X POST http://localhost:8080/v1/responses \
      -H "Content-Type: application/json" \
      -d '{
        "model": "sonar",
        "instructions": "You are a helpful assistant with web search capabilities",
        "input": "What is the latest news in technology?",
        "search_mode": "news",
        "return_images": true
      }'
    ```
  </Tab>

  <Tab title="Go SDK">
    ```go theme={null}
    resp, err := client.ResponsesRequest(schemas.NewBifrostContext(ctx, schemas.NoDeadline), &schemas.BifrostResponsesRequest{
        Provider: schemas.Perplexity,
        Model:    "sonar",
        Input:    messages,
        Params: &schemas.ResponsesParameters{
            Instructions: schemas.Ptr("You are a helpful assistant with web search capabilities"),
            ExtraParams: map[string]interface{}{
                "search_mode": "news",
                "return_images": true,
            },
        },
    })
    ```
  </Tab>
</Tabs>

## Conversion Details

* `instructions` becomes a system message prepended to input messages
* `input` (string or array) converted to user message(s)
* Response converted to Responses API format with same search results and extended usage details

## Response Format

Same as Chat Completions with search results, citations, and extended usage tracking preserved.

## Streaming

Responses streaming uses the same OpenAI-compatible streaming as Chat Completions, with results adapted to Responses format.

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
