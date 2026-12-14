---
title: "Google Gemini: Generate (POST /v1/videos)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/gemini.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Google Gemini: Generate (POST /v1/videos)."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-gemini.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-gemini-8.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-gemini-10.md
---

# Google Gemini

> Source: https://docs.getbifrost.ai/providers/supported-providers/gemini.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Google Gemini: Generate (POST /v1/videos).

## Generate (POST /v1/videos)

Requests use JSON body (application/json).

Request Parameters

| Parameter | Type | Required | Notes |
| - | - | - | - |
| model | string | ✅ | Veo model (e.g., veo-3.1-generate-preview) |
| prompt | string | ✅ | Text description of the video |
| input_reference | string | ❌ | Input image for image-to-video |
| seconds | string | ❌ | Duration → durationSeconds |
| size | string | ❌ | Resolution → aspect ratio (1280x720 → 16:9, 720x1280 → 9:16) |
| negative_prompt | string | ❌ | What to avoid in the video |
| seed | int | ❌ | Seed for reproducibility |
| audio | bool | ❌ | Enable audio generation → generateAudio |
| video_uri | string | ❌ | GCS video URI for video extension |

Extra Params (any unrecognized JSON field is forwarded as extra_params)

| Key | Notes |
| - | - |
| aspectRatio | Override the aspect ratio directly (e.g., "16:9", "9:16"). Takes precedence over size |
| resolution | Native Gemini resolution string |
| sampleCount | Number of samples to generate |
| personGeneration | Person generation policy |
| numberOfVideos | Number of videos to generate |
| storageURI | GCS bucket for output storage |
| compressionQuality | Output compression quality |
| enhancePrompt | Auto-enhance the prompt |
| resizeMode | How to handle size mismatches |
| reference_images | Style/asset reference image objects |
| lastFrame | Last frame image object for interpolation |

Response: [BifrostVideoGenerationResponse](https://github.com/maximhq/bifrost/blob/main/core/schemas/videos.go) - id, status, videos[]

If Gemini filters content for safety, status is failed and content_filter describes the reason.

Job Statuses: in_progress → completed / failed

## Retrieve / Download

| Operation | Endpoint | Notes |
| - | - | - |
| Get status | GET /v1/videos/{id} | Polls the long-running operation |
| Download | GET /v1/videos/{id}/content | Downloads from GCS URI or decodes base64 video |

Video Delete, List, and Remix are not supported.

## 12. Decisions

Gemini Decision models answer [/v1/decisions](by-subject/bifrost/quickstart/bifrost-quickstart-gateway-decisions.md) on the Gemini API's /v1beta/decisions endpoint. They score a fixed set of outcomes in one pass instead of generating text, and return calibrated probabilities. The endpoint is a sibling of the Interactions API: it reads the same content blocks, but it is not an interaction.

| Model | Context limit | Input |
| - | - | - |
| gemini-decision-1 | 262,144 tokens across the input and every question | Text, images, audio, video, and PDFs |

```bash theme={null}
curl -X POST http://localhost:8080/v1/decisions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemini/gemini-decision-1",
    "input": [{"role": "user", "content": [
      {"type": "input_text", "text": "Customer photo for return request #8821."},
      {"type": "input_image", "image_url": "data:image/jpeg;base64,/9j/4AAQ...", "detail": "low"},
      {"type": "input_file", "url": "https://example.com/voicemail.mp3", "mime_type": "audio/mpeg"}
    ]}],
    "questions": [
      {"type": "predicate", "name": "is_damaged", "instructions": "Does the evidence show the item arrived damaged?",
       "criteria": {"true": "The item is broken or dented.", "false": "Only the packaging is marked."}},
      {"type": "choice", "name": "next_action", "instructions": "What should we do?", "choices": [
        {"value": "refund", "description": "Refund without a return."},
        {"value": "replace", "description": "Ship a replacement."}
      ]}
    ]
  }'
```

How Bifrost maps the request:
