---
title: "MachGen"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/machgen.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use MachGen."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-machgen-2.md
---

# MachGen

> Source: https://docs.getbifrost.ai/providers/supported-providers/machgen.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use MachGen.

> MachGen API conversion guide - text-to-video, image-to-video, reference-to-video, and image generation

## Overview

[MachGen](https://www.machgen.ai) serves video and image models (MiniMax H3, Kling, Seedance, Wan, FLUX and more) behind one task-based API. Every request is a task: Bifrost submits it to POST /api/v0/generate, then reads its status and output through the task and asset endpoints.

### Supported Operations

| Operation | Supported | Endpoint |
| - | - | - |
| List Models | ✅ | /api/v0/models |
| Video Generation | ✅ | /api/v0/generate (T2V, I2V, R2V) |
| Video Retrieve | ✅ | /api/v0/tasks/{task_id} |
| Video Download | ✅ | /api/v0/assets/{task_id} |
| Image Generation | ✅ | /api/v0/generate (T2I, I2I) |
| Image Edit | ✅ | /api/v0/generate (I2I) |
| Video Delete | ❌ | - |
| Video List | ❌ | - |
| Video Remix | ❌ | - |

Model IDs are MachGen's own, for example machgen/MiniMax-H3 or machgen/Kling-v3. GET /v1/models lists the models your MachGen key can use, with each one's task types (T2V, I2V, T2I, ...) in supported_methods. See [MachGen models](https://www.machgen.ai/docs/models) for what each model accepts.

## 1. Video Generation

## Generate (POST /v1/videos)

Request Parameters

| Parameter | Type | Required | Notes |
| - | - | - | - |
| model | string | ✅ | MachGen model ID |
| prompt | string | ✅ | Text description of the video |
| input_reference | string | ❌ | Start frame for image-to-video. Must be a public http(s) URL |
| video_uri | string | ❌ | Reference video for reference-to-video. Must be a public http(s) URL |
| seconds | string | ❌ | Duration in whole seconds -> video_config.duration_secs |
| size | string | ❌ | WxH, e.g. 1280x720 -> video_config.height + aspect_ratio (720, 16:9) |
| seed | int | ❌ | Generation seed |
| audio | bool | ❌ | Generate audio, on models that support it |
| negative_prompt | string | ❌ | What to avoid |

The width in size must match one of MachGen's aspect ratios (16:9, 9:16, 1:1, 4:3, 3:4, 4:5, 3:2, 2:3, 21:9), give or take a pixel of rounding. Most models need a height, so send size unless you set video_config yourself. Allowed durations and sizes differ per model; a value the model does not support is rejected with a 400 that names the allowed values.

Extra Params

These MachGen fields have no unified equivalent, so Bifrost reads them from extra params:

| Key | Type | Notes |
| - | - | - |
| task_type | string | Overrides the inferred task type |
| src_image_urls | array | Reference images. Added after input_reference |
| src_video_urls | array | Reference videos. Replaces video_uri |
| src_audio_urls | array | Reference audio |
| subject_to_image_ids | object | Names a reference image for @name mentions in the prompt, e.g. {"alice": [0]} |
| subject_to_video_ids | object | Same for reference videos |
| subject_to_audio_ids | object | Same for reference audio |
| enhance_prompt | bool | Turns prompt enhancement on or off |

Any other MachGen field (for example video_config.fps or reference_video_operation) is forwarded when extra-params passthrough is enabled.

Generation Modes (auto-detected from inputs)
