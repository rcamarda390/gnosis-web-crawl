---
title: "Images: POST /v1/images/variations: request body"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#images
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Images: POST /v1/images/variations: request body."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-images.md
  - by-subject/bifrost-api/general/bifrost-api-images-13.md
  - by-subject/bifrost-api/general/bifrost-api-images-15.md
---

# Images

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#images · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Images: POST /v1/images/variations: request body.

## POST /v1/images/variations: request body

Required: yes.

Content type: multipart/form-data. Schema: object

- model: string, required. Model identifier in format provider/model
- image: string (binary), required. Image file to create variations of. Use field name image for a single file or image[] for multiple (first image is used).
- n: integer. Number of variations to generate
- size: string. Size of the output images. One of: 256x256, 512x512, 1024x1024, 1792x1024, 1024x1792, 1536x1024, 1024x1536, auto
- response_format: string. Format of the response. One of: url, b64_json. Default: "url"
- user: string. User identifier for tracking
- fallbacks: array of Fallback. Fallback models to try if primary model fails
  - provider: ModelProvider, required. AI model provider identifier. One of: anthropic, azure, bedrock, bedrock_mantle, sagemaker, cerebras, cohere, deepseek, gemini, groq, mistral, ollama, opencode-go, opencode-zen, openai, parasail, perplexity, sgl, vertex, openrouter, elevenlabs, huggingface, nebius, xai, replicate, vllm, runway, runware, fireworks, sarvam, wafer, databricks, cloudflare, typesafe, minimax, byteplus, machgen, baseten, kimchi, soniox
  - model: string, required. Model name

## POST /v1/images/variations: responses

Response 200: Successful response. Returns JSON with generated image variation(s).

Content type: application/json. Schema: object

## POST /v1/images/variations: responses (cont. 1)

- id: string. Unique identifier for the generation request
- created: integer (int64). Unix timestamp when the image was created
- model: string. Model used for generation
- data: array of object. Array of generated images
  - id: string. Provider-side asset identifier, when one is assigned. Providers that accept their own asset IDs as inputs (e.g. Runware) allow this to be fed straight into a follow-up task.
  - url: string (uri). URL of the generated image
  - b64_json: string. Base64-encoded image data
  - revised_prompt: string. Revised prompt used for generation
  - index: integer. Index of this image
  - detections: array of object. Regions located by a masking or segmentation operation
    - x_min: integer
    - y_min: integer
    - x_max: integer
    - y_max: integer
- background: string. Background type for the image
- output_format: string. Output image format. One of: png, webp, jpeg
- quality: string. Quality of the generated image
- size: string. Size of the generated image. One of: 256x256, 512x512, 1024x1024, 1792x1024, 1024x1792, 1536x1024, 1024x1536, auto
- usage: object
  - input_tokens: integer. Number of input tokens
  - input_tokens_details: object
    - image_tokens: integer. Tokens used for images
    - text_tokens: integer. Tokens used for text
  - total_tokens: integer. Total tokens used
  - output_tokens: integer. Number of output tokens
  - output_tokens_details: object
    - image_tokens: integer. Tokens used for images
    - text_tokens: integer. Tokens used for text
- extra_fields: BifrostResponseExtraFields. Additional fields included in responses
  - request_type: string. Type of request that was made
  - pricing_request_type: string. Request type used for pricing, when it differs from request_type
  - routing_info: RoutingInfo. Which provider, model and key handled the attempt that produced this response or error, and what the caller asked for. Also sent as x-bifrost-routing-info-* response headers.
