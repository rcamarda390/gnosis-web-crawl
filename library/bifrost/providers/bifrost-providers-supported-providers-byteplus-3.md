---
title: "BytePlus: 2. Responses API"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/byteplus.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use BytePlus: 2. Responses API."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-byteplus.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-byteplus-2.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-byteplus-4.md
---

# BytePlus

> Source: https://docs.getbifrost.ai/providers/supported-providers/byteplus.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use BytePlus: 2. Responses API.

## 2. Responses API

Responses requests go to Ark's native /api/v3/responses, streamed or not. Ark-only fields such as thinking, caching and expire_at can be sent through extra params.

## 3. Embeddings

BytePlus serves embeddings through the multimodal model skylark-embedding-vision-251215 on /api/v3/embeddings/multimodal. That endpoint fuses every part of a request into one vector, so Bifrost sends each input item as its own call, up to 8 at a time, and returns the vectors in input order with usage added up. An item can mix text, image and video parts, and comes back as one vector.

```bash theme={null}
curl -X POST http://localhost:8080/v1/embeddings \
  -H "Content-Type: application/json" \
  -d '{
    "model": "byteplus/skylark-embedding-vision-251215",
    "input": ["first document", "second document"],
    "dimensions": 1024
  }'
```

| Bifrost parameter | Ark field | Notes |
| - | - | - |
| text part | input[] item with type: text | |
| image part | input[] item with type: image_url | URL, or a base64 data URI built from data and mime_type |
| video part | input[] item with type: video_url | |
| dimensions | dimensions | 1024 or 2048 |
| encoding_format | - | Only float is supported. Other values are rejected with a 400. |

Per-item dimensions override the request-level value, since every item is a separate call. task_type and title are not forwarded to BytePlus. Token-ID inputs aren't supported.

## 4. List Models

Ark has no model list endpoint on its API-key surface, so Bifrost lists the models and aliases configured on each key, the same way it does for Fireworks.

## 5. Image Generation and Editing

Seedream generates and edits images through the same endpoint. An edit request sends its source images as Seedream reference images.

```bash theme={null}
curl -X POST http://localhost:8080/v1/images/generations \
  -H "Content-Type: application/json" \
  -d '{
    "model": "byteplus/dola-seedream-5-0-pro-260628",
    "prompt": "A lighthouse at dusk, oil painting",
    "size": "2048x2048",
    "n": 2
  }'
```

| Bifrost parameter | Ark field | Notes |
| - | - | - |
| prompt | prompt | Required |
| size | size | WIDTHxHEIGHT, or a tier such as 2K |
| n | sequential_image_generation: auto and sequential_image_generation_options.max_images | Seedream returns several images through group generation. Capped at 15. |
| input_images (generation), image[] (edit) | image | URLs or base64 data URIs. Masks aren't supported. |
| response_format | response_format | url (default) or b64_json. Image URLs expire after 24 hours. |
| seed, output_format | seed, output_format | |
| extra_params.watermark | watermark | |
| extra_params.sequential_image_generation, extra_params.sequential_image_generation_options | same fields | Override the values derived from n |

Any other extra params, such as background, layer_decomposition or optimize_prompt_options, are sent to Ark unchanged. When content safety blocks some images in a group, Bifrost returns the rest. When it blocks all of them, the request fails with a 400 carrying Ark's error code.

## Streaming

Set stream: true to get each image as soon as Seedream finishes it. Ark streams on Seedream 5.0 lite, 4.5 and 4.0 only. Seedream 5.0 pro and flash reject the request with a 400.

```bash theme={null}
curl -N -X POST http://localhost:8080/v1/images/generations \
  -H "Content-Type: application/json" \
  -d '{
    "model": "byteplus/seedream-4-5-251128",
    "prompt": "The same lighthouse in spring, summer, autumn and winter",
    "n": 4,
    "stream": true
  }'
```

Each image arrives whole, so every image is one image_generation.partial_image event (image_edit.partial_image for edits) carrying its url or b64_json. The stream ends with one image_generation.completed event that carries the usage and repeats the last image. An image blocked by content safety is skipped and the rest keep coming. The stream ends with an error if Ark reports an internal error, or if every image is blocked.
