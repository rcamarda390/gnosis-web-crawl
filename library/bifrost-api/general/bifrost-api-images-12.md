---
title: "Images: POST /v1/images/generations: responses (cont. 6)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#images
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Images: POST /v1/images/generations: responses (cont. 6)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-images.md
  - by-subject/bifrost-api/general/bifrost-api-images-11.md
  - by-subject/bifrost-api/general/bifrost-api-images-13.md
---

# Images

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#images · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Images: POST /v1/images/generations: responses (cont. 6).

## POST /v1/images/generations: responses (cont. 6)

- id: string. Request identifier
- type: string. Type of stream event. One of: image_generation.partial_image, image_generation.completed, error
- partial_image_index: integer. Index of the partial image chunk
- sequence_number: integer. Sequence number for event ordering within the stream
- b64_json: string. Base64-encoded chunk of image data. Optional; either b64_json or url may be present.
- url: string (uri). Optional public URL to the generated image chunk. Used by HuggingFace and other providers that return image URLs instead of base64 data.
- created_at: integer (int64). Timestamp when chunk was created
- size: string. Size of the generated image. One of: 256x256, 512x512, 1024x1024, 1792x1024, 1024x1792, 1536x1024, 1024x1536, auto
- quality: string. Quality setting used
- background: string. Background type used
- output_format: string. Output format used. One of: png, webp, jpeg
- revised_prompt: string. Revised prompt
- usage: object. Token usage
  - input_tokens: integer. Number of input tokens
  - input_tokens_details: object
    - image_tokens: integer. Tokens used for images
    - text_tokens: integer. Tokens used for text
  - total_tokens: integer. Total tokens used
  - output_tokens: integer. Number of output tokens
  - output_tokens_details: object
    - image_tokens: integer. Tokens used for images
    - text_tokens: integer. Tokens used for text
- error: BifrostError. Error response from Bifrost
  - event_id: string
  - type: string
  - is_bifrost_error: boolean
  - status_code: integer
  - error: ErrorField
    - type: string
    - code: string
    - message: string
    - param: string
    - event_id: string
  - extra_fields: BifrostErrorExtraFields
    - routing_info: RoutingInfo. Which provider, model and key handled the attempt that produced this response or error, and what the caller asked for. Also sent as x-bifrost-routing-info-* response headers.
      - (fields of RoutingInfo listed above)

## POST /v1/images/generations: responses (cont. 7)

    - provider: ModelProvider. AI model provider identifier. One of: anthropic, azure, bedrock, bedrock_mantle, sagemaker, cerebras, cohere, deepseek, gemini, groq, mistral, ollama, opencode-go, opencode-zen, openai, parasail, perplexity, sgl, vertex, openrouter, elevenlabs, huggingface, nebius, xai, replicate, vllm, runway, runware, fireworks, sarvam, wafer, databricks, cloudflare, typesafe, minimax, byteplus, machgen, baseten, kimchi, soniox
      - (fields of ModelProvider listed above)
    - original_model_requested: string. Deprecated: use routing_info.primary_model when routing_info.is_fallback is true, otherwise routing_info.model. For the model the caller asked for, read routing_info.requested_model.. Deprecated
    - resolved_model_used: string. Deprecated: use routing_info.resolved_key_alias.model_id when an alias matched, otherwise routing_info.model.. Deprecated
    - request_type: string
    - mcp_request_type: string
    - a2a_request_type: string. Agent Gateway operation, for A2A errors
    - a2a_agent_name: string
    - error_type: string. Normalized, low-cardinality classification of why the request failed, declared by whichever component refused it. Prefixed by fault domain (caller_, policy_, provider_, bifrost_). Absent on failures that were not classified at source.
    - retry_after_ms: integer (int64). The provider's hint for how long to wait before retrying, in milliseconds, read from its retry-after-ms or Retry-After header or its google.rpc.RetryInfo error detail, and clamped to between 1000 and 300000. Absent when the provider gave no explicit hint.
    - raw_request: any. Raw provider request, when raw request capture is enabled
    - raw_response: any. Raw provider response, when raw response capture is enabled
    - converted_request_type: string
    - dropped_compat_plugin_params: array of string
    - latency: integer (int64). Latency in milliseconds
