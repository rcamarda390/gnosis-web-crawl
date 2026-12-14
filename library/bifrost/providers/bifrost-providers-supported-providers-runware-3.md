---
title: "Runware: Examples"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/runware.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Runware: Examples."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-runware.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-runware-2.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-runware-4.md
---

# Runware

> Source: https://docs.getbifrost.ai/providers/supported-providers/runware.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Runware: Examples.

## Examples

> [tab] Image-to-image
>
> ```bash theme={null}
> curl -X POST http://localhost:8080/v1/images/edits \
>   --form 'model="runware/google:4@1"' \
>   --form 'image_url="https://example.com/teapot.jpg"' \
>   --form 'prompt="make the teapot blue"'
> ```

> [tab] Inpainting
>
> ```bash theme={null}
> curl -X POST http://localhost:8080/v1/images/edits \
>   --form 'model="runware/runware:102@1"' \
>   --form 'image[]=@"image.png"' \
>   --form 'mask=@"mask.png"' \
>   --form 'prompt="a bunch of yellow sunflowers"'
> ```

> [tab] Upscale
>
> Per-model tuning that has no Bifrost equivalent goes in settings, which reaches Runware with its JSON types intact.
>
> ```bash theme={null}
> curl -X POST http://localhost:8080/v1/images/edits \
>   -H "Content-Type: application/json" \
>   -d '{
>     "model": "runware/topazlabs:wonder@3.5",
>     "images": ["https://example.com/teapot.jpg"],
>     "type": "upscale",
>     "upscale_factor": 4,
>     "settings": {
>       "enhancementStrength": "high",
>       "grain": { "size": 1.5 }
>     }
>   }'
> ```

> [tab] Background removal
>
> ```bash theme={null}
> curl -X POST http://localhost:8080/v1/images/edits \
>   --form 'model="runware/ideogram:remove-background@0"' \
>   --form 'image_url="https://example.com/teapot.jpg"' \
>   --form 'type="background_removal"'
> ```

> [tab] Segmentation
>
> ```bash theme={null}
> curl -X POST http://localhost:8080/v1/images/edits \
>   --form 'model="runware/runware:35@1"' \
>   --form 'image_url="https://example.com/teapot.jpg"' \
>   --form 'type="segmentation"'
> ```

> [tab] ControlNet
>
> ```bash theme={null}
> curl -X POST http://localhost:8080/v1/images/edits \
>   --form 'model="runware/runware:controlnet-preprocess@canny"' \
>   --form 'image_url="https://example.com/teapot.jpg"' \
>   --form 'type="controlnet_preprocess"'
> ```

## Examples (cont. 1)

Response: same shape as Image Generation (data[].url or data[].b64_json). Masking models additionally return data[].detections[] with the regions they located.

## 3. Video Generation

## Generate (POST /v1/videos)

Video tasks are submitted with deliveryMethod: async and return a queued job. Poll Retrieve until status: completed, then download.

| Parameter | Type | Required | Runware field | Notes |
| - | - | - | - | - |
| model | string | ✅ | model | Runware model (AIR identifier) |
| prompt | string | ❌ | positivePrompt | Text description of the video |
| input_reference | string | ❌ | first frame image | Anchors the first frame → image-to-video |
| video_uri | string | ❌ | inputs.video | Source video URL; used by type: "upscale" and type: "background_removal" |
| negative_prompt | string | ❌ | negativePrompt | What to avoid |
| seed | int | ❌ | seed | Seed for reproducibility |
| size | string | ❌ | width / height | WxH; omitted entirely when not given |
| seconds | string | ❌ | duration | Duration in seconds |
| type | string | ❌ | taskType | 3d, upscale, background_removal |
| output_format | string | ❌ | outputFormat | mp4, webm, mov |

Extra Params: provider-native fields are forwarded when the x-bf-passthrough-extra-params: true header is set. settings and providerSettings are promoted to typed fields and reach Runware without it. taskType remains available as a raw escape hatch for task types Bifrost does not model.

Generation Modes (auto-detected): text-to-video (prompt only) · image-to-video (prompt + input_reference).

> [!NOTE]
>
> Only a handful of video models mark width and height required; Bifrost sends the 16:9 1080p default for those alone. Every other model picks its own dimensions. Passing size always overrides.

Response: [BifrostVideoGenerationResponse](https://github.com/maximhq/bifrost/blob/main/core/schemas/videos.go) with id, status, videos[].

Bifrost statuses (normalized): queued → in_progress → completed / failed. Runware's native statuses are processing, success, error.
