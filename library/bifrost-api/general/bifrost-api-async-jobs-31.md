---
title: "Async Jobs: POST /v1/async/images/edits: request body (cont. 1)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#async-jobs
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Async Jobs: POST /v1/async/images/edits: request body (cont. 1)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-async-jobs.md
  - by-subject/bifrost-api/general/bifrost-api-async-jobs-30.md
  - by-subject/bifrost-api/general/bifrost-api-async-jobs-32.md
---

# Async Jobs

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#async-jobs · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Async Jobs: POST /v1/async/images/edits: request body (cont. 1).

## POST /v1/async/images/edits: request body (cont. 1)

- model: string, required. Model identifier in format provider/model
- images: array of one of: string, object, required. Source images. Entries carrying neither a URL nor bytes are dropped; a request left with no usable image is rejected. Providers treat the first image as the primary one (Runware's seed image, Bedrock's style-transfer base), so the order is part of the contract. Only the reference-image models accept more than one; elsewhere images after the first are dropped.
  - variant 1: string. Public URL, data URI, base64 payload, or provider-side asset ID. Equivalent to the object form's url.
  - variant 2: object. Exactly one of the two properties is expected.
    - url: string. Public URL, data URI, or provider-side asset ID, for providers whose upstream fetches the asset itself (e.g. Runware). Avoids round-tripping the asset through the gateway as base64.
    - image: string (byte). Base64-encoded image bytes
- prompt: string. Text prompt describing the edit. Required except for the operation types that are driven purely by the input image: background_removal, erase_object, upscale, upscale_fast, mask, segmentation, vectorize and controlnet_preprocess.
- mask: string (byte). Optional base64-encoded mask image for inpainting (transparent areas indicate regions to edit). Dropped for models that declare no mask input.
- type: string. Type of edit operation. Support varies by provider; unsupported values are dropped and the request runs as a standard edit.. One of: inpainting, outpainting, background_removal, remove_background, remove_bg, erase_object, recolor, search_replace, control_sketch, control_structure, style_guide, style_transfer, upscale, upscale_fast, upscale_creative, upscale_conservative, mask, segmentation, vectorize, controlnet_preprocess, controlnet, preprocess
- upscale_factor: integer. Multiply each dimension by this factor. type: "upscale" only; mutually exclusive with target_megapixels.

## POST /v1/async/images/edits: request body (cont. 2)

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
