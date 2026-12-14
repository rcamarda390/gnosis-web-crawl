---
title: "Overview: Provider Support Matrix (cont. 6)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/overview.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Overview: Provider Support Matrix (cont. 6)."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-overview.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-overview-3.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-overview-5.md
---

# Overview

> Source: https://docs.getbifrost.ai/providers/supported-providers/overview.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Overview: Provider Support Matrix (cont. 6).

## Provider Support Matrix (cont. 6)

* "Models" refers to the list models operation (/v1/models).
* "Text" refers to the classic text completion interface (/v1/completions).
* "Responses" refers to the OpenAI-style Responses API (/v1/responses). Depending on the provider, Bifrost either uses a native responses endpoint or maps to an equivalent chat API.
* "Images" refers to the Image Generation API (/v1/images/generations).
* "Image Edit" refers to the Image Edit API (/v1/images/edits).
* "Image Variation" refers to the Image Variation API (/v1/images/variations).
* TTS corresponds to /v1/audio/speech and STT to /v1/audio/transcriptions.
* "Files" refers to the Files API operations (/v1/files) for uploading, listing, retrieving, and deleting files.
* "Batch" refers to the Batch API operations (/v1/batches) for creating, listing, retrieving, canceling, and getting results of batch jobs.
* "Rerank" refers to the Rerank APIs (/v1/rerank, /v1/async/rerank, /v1/async/rerank/{job_id}). See each provider page for model-specific requirements.
* "OCR" refers to the OCR APIs (/v1/ocr, /v1/async/ocr, /v1/async/ocr/{job_id}) for optical character recognition on documents and images.
* "Video" refers to Video API operations for generating, retrieving, downloading, deleting, and listing videos.
* "Video Remix" refers to the video remix operation, which generates a new video by transforming an existing one.
* "Containers" refers to the Containers API operations for creating, listing, retrieving, and deleting containers and container files.
* "Passthrough" refers to the Passthrough API, which forwards requests directly to the provider without Bifrost's transformation layer.

## Multimodal Embeddings

The "Embeddings" column above covers text. The /v1/embeddings endpoint also accepts image, audio, video, file (PDF) and token parts, and which of those reach the model depends on the model family rather than the provider:

| Provider / model | Text | Image | Audio | Video | File | Batch (multiple entries) | Per-item params | Media sources |
| - | - | - | - | - | - | - | - | - |
| Gemini gemini-embedding-2-preview | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | inline, Files API URI |
| Gemini gemini-embedding-001 | ✅ | ❌ | ❌ | ❌ | ❌ | ✅ | ✅ | — |
| Vertex gemini-embedding-2-preview | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ❌ | inline, gs://, https:// |
| Vertex multimodalembedding@001 | ✅ | ✅ (max 1) | ❌ | ✅ (max 1) | ❌ | ❌ | ❌ | inline, gs:// |
| Vertex text-embedding-005 and other text models | ✅ | ❌ | ❌ | ❌ | ❌ | ✅ | ❌ | — |
| Cohere embed-v4.0 | ✅ | ✅ | ❌ | ❌ | ❌ | ✅ | ❌ | inline |
| Cohere embed-*-v3.0 | ✅ | ✅ (image-only entries) | ❌ | ❌ | ❌ | ✅ | ❌ | inline |
| Bedrock amazon.titan-embed-image-v1 | ✅ | ✅ (max 1) | ❌ | ❌ | ❌ | ❌ | ❌ | inline |
| Bedrock amazon.titan-embed-text-v1 / v2:0 | ✅ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | — |
| Bedrock cohere.embed-* | ✅ | ✅ | ❌ | ❌ | ❌ | ✅ | ❌ | inline |
| Bedrock amazon.nova-2-multimodal-embeddings-v1:0 | ✅ | ✅ | ✅ | ✅ | ❌ | ❌ | ❌ | inline, s3:// |
| OpenAI, Azure, Mistral, Parasail and other OpenAI-compatible | ✅ (+ tokens) | ❌ | ❌ | ❌ | ❌ | ✅ | ❌ | — |
| Hugging Face | ✅ | ❌ | ❌ | ❌ | ❌ | ✅ | ❌ | — |
| BytePlus skylark-embedding-vision-251215 | ✅ | ✅ | ❌ | ✅ | ❌ | ✅ (one call per entry) | ✅ | inline, https:// |

Notes:

## Multimodal Embeddings (cont. 1)

* All the parts in one input entry produce one vector. Vertex multimodalembedding@001 and Nova are the exceptions: they return a separate vector per modality, labelled with a modality field, and multimodalembedding@001 returns one vector per video segment.
* A part the target model cannot carry returns a 400 naming the modality. Bifrost never drops a part silently.
* Gemini's :batchEmbedContents accepts per-entry task_type / dimensions / title. BytePlus sends every entry as its own call and forwards per-entry dimensions; every other provider returns a 400 for per-item overrides.
* Nova embeds one modality per request; Titan multimodal and Nova take one entry per request.

See the [multimodal embeddings guide](by-subject/bifrost/quickstart/bifrost-quickstart-gateway-multimodal.md) for request shapes, per-model parameters and response fields.
