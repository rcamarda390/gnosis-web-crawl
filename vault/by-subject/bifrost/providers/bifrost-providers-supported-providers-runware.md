---
title: "Runware"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/runware.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Runware."
relates_to: ["bifrost-providers-supported-providers-runware-2"]
---

# Runware

> Source: https://docs.getbifrost.ai/providers/supported-providers/runware.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Runware.

> Runware API conversion guide - text-to-image, image editing, upscaling, background removal, masking, text/image-to-video, 3D generation, and raw task passthrough

## Overview

Runware exposes a single endpoint (`https://api.runware.ai/v1`) that accepts an **array of tasks**, where a `taskType` field selects the operation. Bifrost wraps each request in this array envelope and maps its unified image and video schemas onto the matching task type. Image tasks return synchronously; video and 3D tasks are submitted asynchronously and polled to completion.

Where an operation has no dedicated Bifrost endpoint, a neutral `type` parameter selects it on the closest one - for example `type: "upscale"` on `/v1/images/edits`.

## Supported Operations

<Info>Upscaling, background removal, masking/segmentation, ControlNet preprocessing, and vectorize are available in **Bifrost v2.0.0 and above**.</Info>

| Operation | Supported | Endpoint | Task Type |
| - | - | - | - |
| Image Generation | ✅ | `/v1/images/generations` | `imageInference` |
| Image Edit (image-to-image, inpainting, outpainting) | ✅ | `/v1/images/edits` | `imageInference` |
| Image Upscale | ✅ | `/v1/images/edits` | `upscale` |
| Background Removal | ✅ | `/v1/images/edits` | `removeBackground` |
| Masking / Segmentation | ✅ | `/v1/images/edits` | `imageMasking` |
| ControlNet Preprocess | ✅ | `/v1/images/edits` | `controlNetPreprocess` |
| Vectorize (SVG) | ✅ | `/v1/images/generations`, `/v1/images/edits` | `vectorize` |
| Video Generation | ✅ | `/v1/videos` | `videoInference` (async) |
| Video Upscale | ✅ | `/v1/videos`, `/v1/videos/edits` | `upscale` (async) |
| Video Background Removal | ✅ | `/v1/videos`, `/v1/videos/edits` | `removeBackground` (async) |
| Video Edit (prompt-driven) | ✅ | `/v1/videos/edits` | `videoInference` (async) |
| Video Retrieve / Download | ✅ | `/v1/videos/{id}`, `/v1/videos/{id}/content` | `getResponse` |
| 3D Model Generation | ✅ | `/v1/videos` | `3dInference` (async) |
| Passthrough (any task type) | ✅ | `/runware_passthrough/v1` | raw |
| Image Variation | ❌ | - | - |
| Image / Image Edit (stream) | ❌ | - | - |
| Video Delete / List / Remix | ❌ | - | - |
| Captioning, Audio, Model Training | ❌ | use [Passthrough](#6-passthrough) | - |

<Note>
  Runware returns an exact per-task **cost** when a request sets `includeCost: true`. Bifrost always sets it and surfaces the value as the provider-reported cost, reported under `usage.cost.total_cost`.
</Note>

***

## 1. Image Generation

## Generate (`POST /v1/images/generations`)

| Parameter | Type | Required | Runware field | Notes |
| - | - | - | - | - |
| `model` | string | ✅ | `model` | Runware model (AIR identifier) |
| `prompt` | string | ✅ | `positivePrompt` | Text description of the image |
| `input_images` | string\[] | ❌ | input image | Turns the request into **image-to-image** |
| `negative_prompt` | string | ❌ | `negativePrompt` | What to avoid |
| `size` | string | ❌ | `width` / `height` | `WxH` (default `1024x1024`) |
| `num_inference_steps` | int | ❌ | `steps` | Diffusion steps |
| `seed` | int | ❌ | `seed` | Seed for reproducibility |
| `n` | int | ❌ | `numberResults` | Number of images |
| `response_format` | string | ❌ | `outputType` | `url` → `URL`, `b64_json` → `base64Data`, `data_uri` → `dataURI` |
| `output_format` | string | ❌ | `outputFormat` | `png`/`jpeg`/`webp`/`tiff` → `PNG`/`JPG`/`WEBP`/`TIFF`; `svg` for vectorize |
| `output_compression` | int | ❌ | `outputQuality` | Encoder quality |
| `type` | string | ❌ | `taskType` | `vectorize` for text-to-SVG |

**Extra Params**: any provider-native field (`CFGScale`, `scheduler`, `lora`, `inputs`, ...) is forwarded as-is on this endpoint - no header required. A `seedImage` passed this way takes precedence over `input_images`.

**Response**: [`BifrostImageGenerationResponse`](https://github.com/maximhq/bifrost/blob/main/core/schemas/images.go) with `data[].url` or `data[].b64_json`, plus `data[].id` (the Runware asset UUID, reusable as an input to a later task).
