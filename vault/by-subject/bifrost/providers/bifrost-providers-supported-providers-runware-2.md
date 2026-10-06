---
title: "Runware: Example"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/runware.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Runware: Example."
relates_to: ["bifrost-providers-supported-providers-runware", "bifrost-providers-supported-providers-runware-3"]
---

# Runware

> Source: https://docs.getbifrost.ai/providers/supported-providers/runware.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Runware: Example.

## Example

<Tabs>
  <Tab title="Gateway">
    ```bash theme={null}
    curl -X POST http://localhost:8080/v1/images/generations \
      -H "Content-Type: application/json" \
      -d '{
        "model": "runware/runware:100@1",
        "prompt": "A serene mountain landscape at sunset",
        "size": "1024x1024",
        "n": 1
      }'
    ```
  </Tab>

  <Tab title="Go SDK">
    ```go theme={null}
    resp, err := client.ImageGenerationRequest(schemas.NewBifrostContext(ctx, schemas.NoDeadline), &schemas.BifrostImageGenerationRequest{
    	Provider: schemas.Runware,
    	Model:    "runware:100@1",
    	Input: &schemas.ImageGenerationInput{
    		Prompt: "A serene mountain landscape at sunset",
    	},
    	Params: &schemas.ImageGenerationParameters{
    		Size: schemas.Ptr("1024x1024"),
    		N:    schemas.Ptr(1),
    	},
    })
    ```
  </Tab>
</Tabs>

## Text-to-SVG

The `recraft:v4@vector` family generates an SVG from a prompt:

```bash theme={null}
curl -X POST http://localhost:8080/v1/images/generations \
  -H "Content-Type: application/json" \
  -d '{
    "model": "runware/recraft:v4@vector",
    "prompt": "a simple mountain logo",
    "type": "vectorize"
  }'
```

***

## 2. Image Edit

## Edit (`POST /v1/images/edits`)

This endpoint accepts **JSON** and **multipart/form-data**. Use multipart to upload the image as a file; use JSON to reference it by URL, which passes straight to Runware instead of round-tripping the asset through the gateway as base64.

| Parameter | Runware field | Notes |
| - | - | - |
| `images` | input image | JSON only; a URL string, a Runware asset UUID, or `{ "image": "<base64>" }` |
| `image[]` / `image` | input image | Multipart only; file upload (bytes → data URI) |
| `image_url[]` / `image_url` | input image | Multipart only; Runware asset UUID or public URL |
| `mask` | mask image | Inpainting mask (bytes → data URI) |
| `prompt` | `positivePrompt` | Edit instruction; not required for the operation types below |
| `type` | `taskType` | Selects the operation - see the table below |
| `negative_prompt`, `size`, `num_inference_steps`, `seed`, `n`, `response_format`, `output_format`, `output_compression` | same as [Image Generation](#1-image-generation) | |
| `upscale_factor`, `target_megapixels` | `upscaleFactor`, `targetMegapixels` | `type: "upscale"` only; mutually exclusive |

**Extra Params**: provider-native fields (`strength`, `maskMargin`, `outpaint`, `settings`, `providerSettings`, ...) are forwarded as-is - no header required. Multipart carries every value as a string, so send JSON when a model's parameters are numbers, booleans or nested objects.

## Operation types

| `type` | Task type | Prompt | Output |
| - | - | - | - |
| *(omitted)* | `imageInference` | required | Edited image. Supplying a `mask` makes it inpainting |
| `upscale` | `upscale` | not used | Enlarged image |
| `background_removal` | `removeBackground` | not used | Subject on a transparent background |
| `mask` / `segmentation` | `imageMasking` | not used | Mask image plus `data[].detections[]` |
| `controlnet_preprocess` | `controlNetPreprocess` | not used | Guide image (canny, depth, openpose, ...) |
| `vectorize` | `vectorize` | not used | SVG |

Aliases: `remove_background` and `remove_bg` for `background_removal`; `controlnet` and `preprocess` for `controlnet_preprocess`.

<Note>
  Bifrost sends each model the input shape it declares, so the same request works across all of them. Only the reference-image models (Nano Banana, FLUX, Seedream, Qwen-Image, ...) accept **more than one** input image; elsewhere images after the first are dropped, and a `mask` reaches only models that declare one.
</Note>
