---
title: "AWS Bedrock: Request Parameters"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/bedrock.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use AWS Bedrock: Request Parameters."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-bedrock.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-bedrock-12.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-bedrock-14.md
---

# AWS Bedrock

> Source: https://docs.getbifrost.ai/providers/supported-providers/bedrock.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use AWS Bedrock: Request Parameters.

## Request Parameters

### Parameter Mapping

| Parameter | Transformation |
| - | - |
| max_output_tokens | Renamed to maxTokens (via inferenceConfig) |
| temperature, top_p | Direct pass-through |
| instructions | Becomes system message |
| tools | Schema restructured (see Chat Completions) |
| tool_choice | Type mapped (see Chat Completions) |
| parallel_tool_calls | Same as Chat Completions (Anthropic models only) |
| reasoning | Mapped to thinking/reasoning config (see Reasoning / Thinking) |
| text | Converted to output_format (Bedrock-specific) |
| include | Via extra_params (Bedrock-specific) |
| stop | Via extra_params, renamed to stopSequences |
| truncation | Auto-set to "auto" for computer tools |

### Extra Parameters

Use extra_params (SDK) or pass directly in request body (Gateway):

> [tab] Gateway
>
> ```bash theme={null}
> curl -X POST http://localhost:8080/v1/responses \
>   -H "Content-Type: application/json" \
>   -d '{
>     "model": "bedrock/anthropic.claude-3-5-sonnet-20241022-v2:0",
>     "input": "Hello, how are you?",
>     "stop": ["###"]
>   }'
> ```

> [tab] Go SDK
>
> ```go theme={null}
> resp, err := client.ResponsesRequest(schemas.NewBifrostContext(ctx, schemas.NoDeadline), &schemas.BifrostResponsesRequest{
>     Provider: schemas.Bedrock,
>     Model:    "anthropic.claude-3-5-sonnet-20241022-v2:0",
>     Input:    messages,
>     Params: &schemas.ResponsesParameters{
>         ExtraParams: map[string]interface{}{
>             "stop": []string{"###"},
>         },
>     },
> })
> ```

## Input & Instructions

* Input: String wrapped as user message or array converted to messages
* Instructions: Becomes system message (same extraction as Chat Completions)
* Cache control: Supported on instructions (system) and input messages

## Response Conversion

* stopReason → status: endTurn/stopSequence → completed, maxTokens → incomplete
* usage.inputTokens is aggregated into input_tokens (same semantics as Chat: Bedrock's inputTokens + cacheReadInputTokens + cacheWriteInputTokens rolled up into input_tokens); usage.outputTokens → output_tokens (preserved as-is)
* Cache tokens: cacheReadInputTokens → input_tokens_details.cached_read_tokens | cacheWriteInputTokens → input_tokens_details.cached_write_tokens
* Output items: text → message | toolUse → function_call | thinking → reasoning

## Streaming

Event sequence: response.created → response.in_progress → content_part.start → content_part.delta → content_part.done → output_item.done

## 3. Text Completions (Legacy)

> [!WARNING]
>
> Legacy API using invoke endpoint. Streaming not supported. Only Claude
> (Anthropic) and Mistral models supported.

Request conversion:

* Claude models: Uses Anthropic's /v1/complete format with prompt wrapping
  * prompt auto-wrapped with \n\nHuman: {prompt}\n\nAssistant:
  * max_tokens → max_tokens_to_sample
  * temperature, top_p direct pass-through
  * top_k, stop via extra_params

* Mistral models: Uses standard format
  * max_tokens → max_tokens
  * temperature, top_p direct pass-through
  * stop → stop

Response conversion:

* Claude: completion → choices[0].text
* Mistral: outputs[].text → choices[] (supports multiple)
* stopReason → finish_reason

## 4. Embeddings

Supported embedding models: Titan, Cohere

## Request Parameters

### Parameter Mapping

| Parameter | Transformation | Notes |
| - | - | - |
| input | Direct pass-through | Text or array of texts |
| dimensions | ⚠️ Not supported | Titan has fixed dimensions per model |
| encoding_format | Via extra_params | "base64" or "float" |

Titan-specific:

* No dimension customization
* Fixed output size per model version

Cohere-specific:

* Reuses Cohere format conversion
* Similar parameter mapping to standard Cohere

## Response Conversion

* Titan: embedding → single embedding vector
* Cohere: Reuses Cohere response format with embeddings array
* usage.inputTokens → usage.prompt_tokens

## 5. Image Generation

Supported image generation models: Titan Image Generator v1, Titan Image Generator v2, Nova Canvas v1
