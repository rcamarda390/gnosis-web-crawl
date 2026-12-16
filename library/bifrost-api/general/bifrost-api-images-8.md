---
title: "Images: POST /v1/images/edits: responses (cont. 9)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#images
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Images: POST /v1/images/edits: responses (cont. 9)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-images.md
  - by-subject/bifrost-api/general/bifrost-api-images-7.md
  - by-subject/bifrost-api/general/bifrost-api-images-9.md
---

# Images

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#images · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Images: POST /v1/images/edits: responses (cont. 9).

## POST /v1/images/edits: responses (cont. 9)

      - subject_token_missing: boolean. token_exchange only. True when there was nothing to exchange, including when the caller's Bifrost sign-in has expired; message says which
      - exchange_error: string. token_exchange only. The identity provider's error code and description when it refused the exchange
    - billed_usage: BifrostLLMUsage. Token usage information
      - prompt_tokens: integer. Total input tokens including any prompt-cache tokens (read + write). Subtract prompt_tokens_details.cached_read_tokens and prompt_tokens_details.cached_write_tokens to get the non-cached portion.
      - prompt_tokens_details: ChatPromptTokensDetails
      - completion_tokens: integer. Number of output/completion tokens generated.
      - completion_tokens_details: ChatCompletionTokensDetails
      - total_tokens: integer
      - tool_usage: object. Counts of provider-hosted (server-side) tool calls billed per call.
      - cost: BifrostCost. Cost breakdown for the request
- extra_fields: BifrostResponseExtraFields. Additional fields included in responses
  - (fields of BifrostResponseExtraFields listed above)

Response 400: Bad request. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

## POST /v1/images/generations

Generate an image

Generates images from text prompts using the specified model.

Operation ID: imageGeneration. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

## POST /v1/images/generations: request body

Required: yes.

Content type: application/json. Schema: object

- model: string, required. Model identifier in format provider/model
- prompt: string, required. Text prompt to generate image
- n: integer. Number of images to generate
- size: string. Size of the generated image. One of: 256x256, 512x512, 1024x1024, 1792x1024, 1024x1792, 1536x1024, 1024x1536, auto
- quality: string. Quality of the generated image. One of: auto, high, medium, low, hd, standard
- style: string. Style of the generated image. One of: natural, vivid
- response_format: string. Format of the response. data_uri is supported by providers that return an inline data URI (e.g. Runware).. One of: url, b64_json, data_uri. Default: "url"
- input_images: array of string. Input images for image-to-image generation, as public URLs, provider-side asset IDs, or base64 data URIs. Providers that accept only a single input use the first entry.
- aspect_ratio: string. Aspect ratio of the generated image (e.g. 16:9), for providers that accept one in place of size
- type: string. Operation selector for providers that expose more than one generation task (e.g. vectorize for text-to-SVG on Runware). Omit for standard generation.
- background: string. Background type for the image. One of: transparent, opaque, auto
- moderation: string. Content moderation level. One of: low, auto
- partial_images: integer. Number of partial images to generate
- output_compression: integer. Compression level (0-100%)
- output_format: string. Output image format. svg applies to vectorize operations. One of: png, webp, jpeg, tiff, svg
- user: string. User identifier for tracking
- seed: integer. Seed for reproducible image generation
- negative_prompt: string. Negative prompt to guide what to avoid in generation
- num_inference_steps: integer. Number of inference steps for generation
