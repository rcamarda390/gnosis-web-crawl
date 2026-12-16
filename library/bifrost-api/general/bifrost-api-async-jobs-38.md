---
title: "Async Jobs: POST /v1/async/images/generations: request body"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#async-jobs
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Async Jobs: POST /v1/async/images/generations: request body."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-async-jobs.md
  - by-subject/bifrost-api/general/bifrost-api-async-jobs-37.md
  - by-subject/bifrost-api/general/bifrost-api-async-jobs-39.md
---

# Async Jobs

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#async-jobs · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Async Jobs: POST /v1/async/images/generations: request body.

## POST /v1/async/images/generations: request body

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

## POST /v1/async/images/generations: request body (cont. 1)

- stream: boolean. Whether to stream the response. When true, images are sent as SSE. When streaming, providers may return base64 chunks (b64_json) and/or URLs (url) depending on provider and configuration.. Default: false
- fallbacks: array of Fallback. Fallback models to try if primary model fails
  - provider: ModelProvider, required. AI model provider identifier. One of: anthropic, azure, bedrock, bedrock_mantle, sagemaker, cerebras, cohere, deepseek, gemini, groq, mistral, ollama, opencode-go, opencode-zen, openai, parasail, perplexity, sgl, vertex, openrouter, elevenlabs, huggingface, nebius, xai, replicate, vllm, runway, runware, fireworks, sarvam, wafer, databricks, cloudflare, typesafe, minimax, byteplus, machgen, baseten, kimchi, soniox
  - model: string, required. Model name

## POST /v1/async/images/generations: responses

Response 202: Job accepted for processing

Content type: application/json. Schema: AsyncJobResponse
Response returned when creating or polling an async job
