---
title: "Multimodal Support: Vertex AI"
category: quickstart
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/quickstart/gateway/multimodal.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Multimodal Support: Vertex AI."
relates_to:
  - by-subject/bifrost/quickstart/bifrost-quickstart-gateway-multimodal.md
  - by-subject/bifrost/quickstart/bifrost-quickstart-gateway-multimodal-5.md
  - by-subject/bifrost/quickstart/bifrost-quickstart-gateway-multimodal-7.md
---

# Multimodal Support

> Source: https://docs.getbifrost.ai/quickstart/gateway/multimodal.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Multimodal Support: Vertex AI.

## Vertex AI

Vertex has three embedding APIs, and Bifrost picks the right one from the model name. Project and region come from the Vertex key configuration, not the request body.

| Model | Vertex endpoint | Input |
| - | - | - |
| text-embedding-005, text-multilingual-embedding-002 and other text models | :predict | Text only. Multiple entries become one instance each. dimensions → outputDimensionality; task_type and title are set per instance; auto_truncate defaults to true. |
| gemini-embedding-2-preview | :embedContent | Same parts as Gemini above, one entry per request (the endpoint has no batch form; a second entry returns 400). |
| multimodalembedding@001 | :predict (multimodal) | One entry with any number of text parts, at most one image and at most one video. Audio and file parts are rejected. |

#### gemini-embedding-2-preview on Vertex

Everything in the Gemini section applies, with one addition: gs:// URIs are accepted on image, audio, video and file parts, because Vertex resolves Cloud Storage itself. https:// URLs work when Vertex can fetch them; prefer gs:// for anything large.

```bash theme={null}
curl -X POST http://localhost:8080/v1/embeddings \
  -H "Content-Type: application/json" \
  -d '{
    "model": "vertex/gemini-embedding-2-preview",
    "input": [
      [
        { "type": "video", "video": { "url": "gs://my-bucket/clip.mp4", "mime_type": "video/mp4" } }
      ]
    ],
    "task_type": "RETRIEVAL_DOCUMENT"
  }'
```

#### multimodalembedding@001

This model returns a separate 1408-dimension vector per modality, all in the same embedding space. Image and video URLs must be gs://; inline base64 data URIs are also accepted.

## Vertex AI (cont. 1)

```bash theme={null}
curl -X POST http://localhost:8080/v1/embeddings \
  -H "Content-Type: application/json" \
  -d '{
    "model": "vertex/multimodalembedding@001",
    "input": [
      [
        { "type": "text",  "text": "product photo" },
        { "type": "image", "image": { "url": "gs://my-bucket/photo.jpg" } }
      ]
    ]
  }'
```

Response contains one vector per modality:

```json theme={null}
{
  "data": [
    { "index": 0, "modality": "text",  "embedding": [0.12, -0.34, ...] },
    { "index": 1, "modality": "image", "embedding": [0.56, -0.78, ...] }
  ],
  "usage": null
}
```

Video is embedded as a sequence of segments. Add a video_config to the video part:

| Field | Description |
| - | - |
| start_offset_sec | Where sampling begins. |
| end_offset_sec | Where sampling stops. |
| interval_sec | Gap between segment embeddings. Minimum 4 seconds. |

```bash theme={null}
curl -X POST http://localhost:8080/v1/embeddings \
  -H "Content-Type: application/json" \
  -d '{
    "model": "vertex/multimodalembedding@001",
    "input": [
      [
        { "type": "text",  "text": "product demo" },
        { "type": "video", "video": { "url": "gs://my-bucket/demo.mp4" },
          "video_config": { "start_offset_sec": 0, "end_offset_sec": 16, "interval_sec": 8 } }
      ]
    ]
  }'
```

Each segment arrives as its own entry carrying a video_segment:

```json theme={null}
{
  "data": [
    { "index": 0, "modality": "text",  "embedding": [ ... ] },
    { "index": 1, "modality": "video", "video_segment": { "start_offset_sec": 0, "end_offset_sec": 8 },  "embedding": [ ... ] },
    { "index": 2, "modality": "video", "video_segment": { "start_offset_sec": 8, "end_offset_sec": 16 }, "embedding": [ ... ] }
  ]
}
```

dimensions maps to the model's parameters.dimension. This model does not report token usage, so usage is null.
