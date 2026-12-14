---
title: "Multimodal Support: Content parts"
category: quickstart
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/quickstart/gateway/multimodal.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Multimodal Support: Content parts."
relates_to:
  - by-subject/bifrost/quickstart/bifrost-quickstart-gateway-multimodal.md
  - by-subject/bifrost/quickstart/bifrost-quickstart-gateway-multimodal-3.md
  - by-subject/bifrost/quickstart/bifrost-quickstart-gateway-multimodal-5.md
---

# Multimodal Support

> Source: https://docs.getbifrost.ai/quickstart/gateway/multimodal.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Multimodal Support: Content parts.

## Content parts

| Type | Payload field | Notes |
| - | - | - |
| text | text | Plain string. Several text parts in one entry are joined by the provider converter. |
| image | image | Media part. |
| audio | audio | Media part. |
| video | video | Media part, plus an optional video_config (see Vertex multimodalembedding@001). |
| file | file | Media part, for documents such as PDF. |
| tokens | tokens | Array of integer token IDs. OpenAI-compatible providers only; cannot be mixed with text in one request. |

Every media part is the same object:

| Field | Type | Required | Description |
| - | - | - | - |
| data | string | One of data / url | Inline content as a base64 data URI (data:image/png;base64,...). Raw base64 is accepted when mime_type is set. |
| url | string | One of data / url | A reference the provider can resolve. Which schemes are accepted is provider-specific (see the per-provider sections). |
| mime_type | string | No | Media type. Required by some providers when it cannot be derived from data or the URL. |
| filename | string | No | Display name, forwarded where the provider has a field for it. |

Validation runs before plugins and before the provider is called: each part must set exactly one modality, a media part must set exactly one of data or url, and an empty entry returns 400.

## Request parameters

These top-level fields apply to every entry unless an entry overrides them (see Per-Item Parameters):

| Field | Type | Description |
| - | - | - |
| encoding_format | string | float (default), base64, or for Cohere-family models int8, uint8, binary, ubinary. |
| dimensions | integer | Output vector size. Mapped to each provider's own field name. |
| task_type | string | Intended use of the vector, e.g. RETRIEVAL_QUERY / RETRIEVAL_DOCUMENT on Gemini and Vertex, or an embeddingPurpose value on Nova. |
| title | string | Document title. Gemini and Vertex text models only. |
| auto_truncate | boolean | Truncate inputs that exceed the model's limit instead of failing. Gemini and Vertex. |

Any other top-level field (for example Cohere's input_type, Nova's embeddingMode, or Gemini's embedContentConfig) is forwarded to the provider as-is.

encoding_format: "base64" works on every provider. Where the model has a native base64 output (OpenAI, Cohere Embed v4) it is forwarded; everywhere else Bifrost encodes the float vector as little-endian float32 base64, the same layout OpenAI uses.

## Response fields

Each entry in data has index, object and embedding, plus three optional fields that are present only when a provider needs them:

| Field | Description |
| - | - |
| modality | text, image, audio, video or audio_video. Set when a provider returns separate vectors per modality (Vertex multimodalembedding@001, Nova). |
| video_segment | { "start_offset_sec", "end_offset_sec" } on video vectors that cover a slice of the clip. |
| encoding_format | Which representation this vector is, when a provider returns several for one input (Cohere embedding_types). |
