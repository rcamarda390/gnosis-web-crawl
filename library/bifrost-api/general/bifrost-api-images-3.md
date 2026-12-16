---
title: "Images: POST /v1/images/edits: request body (cont. 4)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#images
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Images: POST /v1/images/edits: request body (cont. 4)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-images.md
  - by-subject/bifrost-api/general/bifrost-api-images-2.md
  - by-subject/bifrost-api/general/bifrost-api-images-4.md
---

# Images

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#images · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Images: POST /v1/images/edits: request body (cont. 4).

## POST /v1/images/edits: request body (cont. 4)

- model: string, required. Model identifier in format provider/model
- prompt: string. Text prompt describing the edit. Required except for the operation types that are driven purely by the input image: background_removal, erase_object, upscale, upscale_fast, mask, segmentation, vectorize and controlnet_preprocess.
- image: string (binary). Image file to edit. Use field name image for a single file or image[] for multiple files. Either image or image_url is required.
- image_url: string. Input image as a public URL or provider-side asset ID, for providers whose upstream fetches the asset itself (e.g. Runware). Use image_url for one or image_url[] for several; this avoids round-tripping the asset through the gateway as base64. Uploads keep their leading position, and providers treat the first image as the primary one.
- mask: string (binary). Optional mask image for inpainting (transparent areas indicate regions to edit). Dropped for models that declare no mask input.
- type: string. Type of edit operation. Support varies by provider; unsupported values are dropped and the request runs as a standard edit.. One of: inpainting, outpainting, background_removal, remove_background, remove_bg, erase_object, recolor, search_replace, control_sketch, control_structure, style_guide, style_transfer, upscale, upscale_fast, upscale_creative, upscale_conservative, mask, segmentation, vectorize, controlnet_preprocess, controlnet, preprocess
- upscale_factor: integer. Multiply each dimension by this factor. type: "upscale" only; mutually exclusive with target_megapixels.
- target_megapixels: integer. Target output size in megapixels. type: "upscale" only; mutually exclusive with upscale_factor.
- n: integer. Number of images to generate
- size: string. Size of the output image. One of: 256x256, 512x512, 1024x1024, 1536x1024, 1024x1536, auto

## POST /v1/images/edits: request body (cont. 5)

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
  - (fields of Fallback listed above)

## POST /v1/images/edits: responses

Response 200: Successful response. Returns JSON for non-streaming requests, or Server-Sent Events (SSE) stream when stream=true. When streaming, events are sent with the following event types: - image_edit.partial_image: Intermediate image chunks with base64-encoded image data - image_edit.completed: Final event for each image with usage information - error: Error events with error details

Content type: application/json. Schema: object
