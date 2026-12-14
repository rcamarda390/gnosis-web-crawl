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
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-runware-3.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-runware-5.md
---

# Runware

> Source: https://docs.getbifrost.ai/providers/supported-providers/runware.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Runware: Examples.

## Examples

> [tab] Text-to-video
>
> ```bash theme={null}
> curl -X POST http://localhost:8080/v1/videos \
>   -H "Content-Type: application/json" \
>   -d '{
>     "model": "runware/klingai:6@0",
>     "prompt": "a red ceramic teapot on a table, slow camera pan"
>   }'
> ```

> [tab] Image-to-video
>
> ```bash theme={null}
> curl -X POST http://localhost:8080/v1/videos \
>   -H "Content-Type: application/json" \
>   -d '{
>     "model": "runware/klingai:kling-video@3-pro",
>     "prompt": "slow camera pan around the teapot",
>     "input_reference": "https://example.com/teapot.jpg"
>   }'
> ```

> [tab] Upscale
>
> ```bash theme={null}
> curl -X POST http://localhost:8080/v1/videos \
>   -H "Content-Type: application/json" \
>   -d '{
>     "model": "runware/bytedance:50@1",
>     "type": "upscale",
>     "video_uri": "https://example.com/clip.mp4"
>   }'
> ```

> [tab] Background removal
>
> ```bash theme={null}
> curl -X POST http://localhost:8080/v1/videos \
>   -H "Content-Type: application/json" \
>   -d '{
>     "model": "runware/bria:51@1",
>     "type": "background_removal",
>     "video_uri": "https://example.com/clip.mp4",
>     "output_format": "webm"
>   }'
> ```

## Retrieve / Download

| Operation | Endpoint | Notes |
| - | - | - |
| Get status | GET /v1/videos/{id} | Polls via a getResponse task; poll until status: completed |
| Download content | GET /v1/videos/{id}/content | Downloads the raw artifact bytes from the task's output URL |

> [!NOTE]
>
> Video Delete, List, and Remix are not supported by Runware.

## 4. Video Edit

## Edit (POST /v1/videos/edits)

Operates on an existing video. The source is supplied as a Runware asset UUID, a URL, or an upload, and the type parameter picks the operation. Like generation, these are async - poll and download through the same endpoints.

| Parameter | Runware field | Notes |
| - | - | - |
| video | inputs.video | URL, file upload, or an asset ID from videos[].id |
| prompt | positivePrompt | Edit instruction; not used by upscale or background removal |
| type | taskType | *(omitted)* → videoInference, upscale, background_removal |
| seed, output_format | seed, outputFormat | outputFormat accepts mp4, webm, mov; background removal needs webm |
| upscale_factor, target_megapixels | upscaleFactor, targetMegapixels | type: "upscale" only; not every upscaler accepts them |

```bash theme={null}
curl -X POST http://localhost:8080/v1/videos/edits \
  -H "Content-Type: application/json" \
  -d '{
    "model": "runware/bria:51@1",
    "video": { "url": "https://example.com/clip.mp4" },
    "type": "background_removal",
    "output_format": "webm"
  }'
```

## 5. 3D Model Generation

Runware's 3D models (TRELLIS, Tripo, Hunyuan 3D, Rodin, Meshy) run as the 3dInference task type on the same async submit-then-poll lifecycle as video. Drive them through POST /v1/videos with type: "3d". The finished mesh is returned under videos[] with content_type: model/gltf-binary.

Text-to-3D uses prompt alone. Image-to-3D uses input_reference.

> [!NOTE]
>
> Runware rejects a 3D task that carries both an input image and a prompt. When you supply input_reference, Bifrost drops the prompt so the request succeeds - the image is the subject.

Models differ in whether they take the image singly or as an array; Bifrost sends the form each model declares.

```bash theme={null}
# 1. Submit (returns a queued job with an id)
curl -X POST http://localhost:8080/v1/videos \
  -H "Content-Type: application/json" \
  -d '{
    "model": "runware/tencent:hunyuan-3d@3.1-pro",
    "type": "3d",
    "input_reference": "https://example.com/teapot.jpg"
  }'

# 2. Poll until status is completed
curl http://localhost:8080/v1/videos/<id-from-step-1>

# 3. Download the mesh
curl -o model.glb http://localhost:8080/v1/videos/<id-from-step-1>/content
```

A completed response looks like:

```json theme={null}
{
  "status": "completed",
  "videos": [
    { "type": "url", "url": "https://im.runware.ai/.../model.glb", "content_type": "model/gltf-binary" }
  ],
  "usage": { "cost": { "total_cost": 0.375 } }
}
```
