---
title: "Runware: Generate (`POST /v1/videos`)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/runware.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Runware: Generate (`POST /v1/videos`)."
relates_to: ["bifrost-providers-supported-providers-runware", "bifrost-providers-supported-providers-runware-3", "bifrost-providers-supported-providers-runware-5"]
---

# Runware

> Source: https://docs.getbifrost.ai/providers/supported-providers/runware.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Runware: Generate (`POST /v1/videos`).

## Generate (`POST /v1/videos`)

Video tasks are submitted with `deliveryMethod: async` and return a queued job. Poll [Retrieve](#retrieve--download) until `status: completed`, then download.

| Parameter | Type | Required | Runware field | Notes |
| - | - | - | - | - |
| `model` | string | ✅ | `model` | Runware model (AIR identifier) |
| `prompt` | string | ❌ | `positivePrompt` | Text description of the video |
| `input_reference` | string | ❌ | first frame image | Anchors the **first** frame → **image-to-video** |
| `video_uri` | string | ❌ | `inputs.video` | Source video URL; used by `type: "upscale"` and `type: "background_removal"` |
| `negative_prompt` | string | ❌ | `negativePrompt` | What to avoid |
| `seed` | int | ❌ | `seed` | Seed for reproducibility |
| `size` | string | ❌ | `width` / `height` | `WxH`; omitted entirely when not given |
| `seconds` | string | ❌ | `duration` | Duration in seconds |
| `type` | string | ❌ | `taskType` | `3d`, `upscale`, `background_removal` |
| `output_format` | string | ❌ | `outputFormat` | `mp4`, `webm`, `mov` |

**Extra Params**: provider-native fields are forwarded when the `x-bf-passthrough-extra-params: true` header is set. `settings` and `providerSettings` are promoted to typed fields and reach Runware without it. `taskType` remains available as a raw escape hatch for task types Bifrost does not model.

**Generation Modes** (auto-detected): **text-to-video** (`prompt` only) · **image-to-video** (`prompt` + `input_reference`).

<Note>
  Only a handful of video models mark width and height required; Bifrost sends the 16:9 1080p default for those alone. Every other model picks its own dimensions. Passing `size` always overrides.
</Note>

**Response**: [`BifrostVideoGenerationResponse`](https://github.com/maximhq/bifrost/blob/main/core/schemas/videos.go) with `id`, `status`, `videos[]`.

**Bifrost statuses** (normalized): `queued` → `in_progress` → `completed` / `failed`. Runware's native statuses are `processing`, `success`, `error`.

## Examples

<Tabs>
  <Tab title="Text-to-video">
    ```bash theme={null}
    curl -X POST http://localhost:8080/v1/videos \
      -H "Content-Type: application/json" \
      -d '{
        "model": "runware/klingai:6@0",
        "prompt": "a red ceramic teapot on a table, slow camera pan"
      }'
    ```
  </Tab>

  <Tab title="Image-to-video">
    ```bash theme={null}
    curl -X POST http://localhost:8080/v1/videos \
      -H "Content-Type: application/json" \
      -d '{
        "model": "runware/klingai:kling-video@3-pro",
        "prompt": "slow camera pan around the teapot",
        "input_reference": "https://example.com/teapot.jpg"
      }'
    ```
  </Tab>

  <Tab title="Upscale">
    ```bash theme={null}
    curl -X POST http://localhost:8080/v1/videos \
      -H "Content-Type: application/json" \
      -d '{
        "model": "runware/bytedance:50@1",
        "type": "upscale",
        "video_uri": "https://example.com/clip.mp4"
      }'
    ```
  </Tab>

  <Tab title="Background removal">
    ```bash theme={null}
    curl -X POST http://localhost:8080/v1/videos \
      -H "Content-Type: application/json" \
      -d '{
        "model": "runware/bria:51@1",
        "type": "background_removal",
        "video_uri": "https://example.com/clip.mp4",
        "output_format": "webm"
      }'
    ```
  </Tab>
</Tabs>

## Retrieve / Download

| Operation | Endpoint | Notes |
| - | - | - |
| Get status | `GET /v1/videos/{id}` | Polls via a `getResponse` task; poll until `status: completed` |
| Download content | `GET /v1/videos/{id}/content` | Downloads the raw artifact bytes from the task's output URL |

<Note>
  Video Delete, List, and Remix are not supported by Runware.
</Note>

***

## 4. Video Edit
