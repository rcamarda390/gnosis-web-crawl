---
title: "Images"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#images
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Images."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-images-2.md
---

# Images

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#images · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Images.

Image generations, editing, and variations

Operations: 3.

## POST /v1/images/edits

Edit an image

Edits an image using a text prompt and optional mask. Accepts either application/json (sources
as URLs or base64 under images) or multipart/form-data (to upload the image as image or
image[]). Requires at least model, one image, and prompt - the latter except for the
operation types driven purely by the input image, e.g. background_removal. Only the JSON body
preserves the types of provider-native extra params; multipart carries every value as a string.

Operation ID: imageEdit. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

## POST /v1/images/edits: request body

Required: yes.

Content type: application/json. Schema: object
JSON encoding of an image edit. Sources are supplied as an images array, the same nested form /v1/videos/edits uses for its source video. Unrecognised top-level fields are forwarded to the provider as extra params with their JSON types intact, which is what a model's nested tuning object needs (e.g. Runware's settings and providerSettings). To upload the image as a file, post multipart/form-data instead - see ImageEditMultipartRequest.

## POST /v1/images/edits: request body (cont. 1)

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
