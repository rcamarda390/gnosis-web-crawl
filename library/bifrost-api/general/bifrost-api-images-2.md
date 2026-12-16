---
title: "Images: POST /v1/images/edits: request body (cont. 2)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#images
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Images: POST /v1/images/edits: request body (cont. 2)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-images.md
  - by-subject/bifrost-api/general/bifrost-api-images-3.md
---

# Images

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#images · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Images: POST /v1/images/edits: request body (cont. 2).

## POST /v1/images/edits: request body (cont. 2)

- target_megapixels: integer. Target output size in megapixels. type: "upscale" only; mutually exclusive with upscale_factor.
- n: integer. Number of images to generate
- size: string. Size of the output image. One of: 256x256, 512x512, 1024x1024, 1536x1024, 1024x1536, auto
- response_format: string. Format of the response. data_uri is supported by providers that return an inline data URI (e.g. Runware).. One of: url, b64_json, data_uri. Default: "url"
- stream: boolean. When true, stream the response via Server-Sent Events. Default: false
- background: string. Background type for the image. One of: transparent, opaque, auto
- input_fidelity: string. How closely to follow the original image. One of: low, high
- partial_images: integer. Number of partial images to generate when streaming
- quality: string. Quality of the output image. One of: auto, high, medium, low, standard
- output_format: string. Output image format. svg applies to vectorize operations. One of: png, webp, jpeg, tiff, svg
- num_inference_steps: integer. Number of inference steps
- seed: integer. Seed for reproducible editing
- output_compression: integer. Compression level (0-100%)
- negative_prompt: string. What to avoid in the edit
- user: string. User identifier for tracking
- fallbacks: array of Fallback. Fallback models to try if primary model fails
  - provider: ModelProvider, required. AI model provider identifier. One of: anthropic, azure, bedrock, bedrock_mantle, sagemaker, cerebras, cohere, deepseek, gemini, groq, mistral, ollama, opencode-go, opencode-zen, openai, parasail, perplexity, sgl, vertex, openrouter, elevenlabs, huggingface, nebius, xai, replicate, vllm, runway, runware, fireworks, sarvam, wafer, databricks, cloudflare, typesafe, minimax, byteplus, machgen, baseten, kimchi, soniox
  - model: string, required. Model name
Content type: multipart/form-data. Schema: object

## POST /v1/images/edits: request body (cont. 3)

Multipart encoding of an image edit, and the only encoding that can upload the image as a file. This is what the official OpenAI SDKs send unconditionally. Every value crosses the wire as a string, so provider-native extra params arrive as strings; post application/json instead when a provider expects them as numbers, booleans or nested objects - see ImageEditRequest.
