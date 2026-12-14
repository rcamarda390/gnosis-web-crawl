---
title: "MachGen: Generate (POST /v1/videos) (cont. 1)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/machgen.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use MachGen: Generate (POST /v1/videos) (cont. 1)."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-machgen.md
---

# MachGen

> Source: https://docs.getbifrost.ai/providers/supported-providers/machgen.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use MachGen: Generate (POST /v1/videos) (cont. 1).

## Generate (POST /v1/videos) (cont. 1)

* Text-to-video (T2V): prompt only
* Image-to-video (I2V): prompt + input_reference (or src_image_urls: a start frame and optional end frame)
* Reference-to-video (R2V): any reference video or audio, or any subject_to_*_ids map

```bash theme={null}
curl http://localhost:8080/v1/videos \
  -H "Content-Type: application/json" \
  -d '{
    "model": "machgen/MiniMax-H3",
    "prompt": "@alice waves to @bob across a busy street",
    "seconds": "5",
    "size": "1366x768",
    "src_image_urls": ["https://example.com/alice.png", "https://example.com/bob.png"],
    "subject_to_image_ids": {"alice": [0], "bob": [1]}
  }'
```

Response: [BifrostVideoGenerationResponse](https://github.com/maximhq/bifrost/blob/main/core/schemas/videos.go) with id, status, videos[]

Bifrost statuses (normalized): queued -> in_progress -> completed / failed

MachGen's native statuses are PENDING, RUNNING, COMPLETED and FAILED. A failed task carries MachGen's error_msg in error.message.

A few MachGen models have a second name. For those, model on a retrieved video is MachGen's internal id, for example MiniMax-H3-MultiMax for a video requested as MiniMax-H3-Turbo. Image responses always carry the model you asked for, without the machgen/ prefix: a request for machgen/FLUX.2-dev returns FLUX.2-dev.

## Retrieve / Download

| Operation | Endpoint | Notes |
| - | - | - |
| Get status | GET /v1/videos/{id} | Poll until status: completed |
| Download content | GET /v1/videos/{id}/content | Returns the MP4 bytes |

MachGen asset URLs need your MachGen API key, so download through Bifrost rather than from videos[].url directly.

## 2. Image Generation and Edit

POST /v1/images/generations runs a T2I task, or I2I when input_images are given. POST /v1/images/edits runs I2I.

| Parameter | Notes |
| - | - |
| size | WxH -> image_config.height + aspect_ratio |
| aspect_ratio | Overrides the ratio taken from size |
| num_inference_steps | -> image_config.infer_steps |
| seed | Generation seed |
| n | Must be 1; each task makes one image |

Images for I2I must be public http(s) URLs. Uploaded image bytes and inline data: URLs are rejected with a 400, and the same applies to every image, video and audio source on video requests.

Bifrost waits for the task to finish and returns the image as b64_json. The wait is bounded by the provider's request timeout, so raise network_config.default_request_timeout_in_seconds for slower models.

## Setup & Configuration

Get an API key (it starts with MGA_) from your [MachGen profile](https://www.machgen.ai/profile/api-keys).

> [tab] Web UI
>
> 1. Navigate to Models > Model Providers. Look for MachGen under Configured Providers. If it is missing, click on Add New Provider and select MachGen.
> 2. Click Add Key or edit an existing key.
> 3. Set a name for your key.
> 4. Paste your API key directly or use an environment variable (for example, env.MACHGEN_API_KEY).
> 5. Set Allowed Models to All Models (default) or the specific model allowlist you want this key to serve.
> 6. Save the provider configuration.

> [tab] config.json
>
> ```json theme={null}
> {
>   "providers": {
>     "machgen": {
>       "keys": [
>         {
>           "name": "machgen-key-1",
>           "value": "env.MACHGEN_API_KEY",
>           "models": [
>             "*"
>           ],
>           "weight": 1.0
>         }
>       ],
>       "network_config": {
>         "default_request_timeout_in_seconds": 300
>       }
>     }
>   }
> }
> ```

> [tab] API
>
> Refer to the API documentation for [Provider Keys Management](https://docs.getbifrost.ai/api-reference/providers/create-a-key-for-a-provider.md).

> [tab] Go SDK
>
> ```go theme={null}
> case schemas.MachGen:
> return []schemas.Key{{
>         Name:   "machgen-key-1",
>         Value:  *schemas.NewSecretVar("env.MACHGEN_API_KEY"),
>         Models: []string{"*"},
>         Weight: 1.0,
>     }}, nil
> ```

## Reference Links

* [MachGen API Documentation](https://www.machgen.ai/docs/rest_api)
* [MachGen Models](https://www.machgen.ai/docs/models)
