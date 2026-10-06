---
title: "Overview: Provider Support Matrix (cont. 4)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/overview.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Overview: Provider Support Matrix (cont. 4)."
relates_to: ["bifrost-providers-supported-providers-overview", "bifrost-providers-supported-providers-overview-2", "bifrost-providers-supported-providers-overview-4"]
---

# Overview

> Source: https://docs.getbifrost.ai/providers/supported-providers/overview.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Overview: Provider Support Matrix (cont. 4).

## Provider Support Matrix (cont. 4)

| Provider | Models | Text | Text (stream) | Chat | Chat (stream) | Responses | Responses (stream) | Images | Images (stream) | Image Edit | Image Edit (stream) | Image Variation | Embeddings | TTS | TTS (stream) | STT | STT (stream) | Files | Batch | Count tokens | Rerank | Decisions | OCR | Video | Video Remix | Containers | Passthrough | Passthrough (stream) |
| - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| xAI (`xai/<model>`) | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ |

* 🟡 Not supported by the downstream provider, but internally implemented by Bifrost as a fallback.
* ❌ Not supported by the downstream provider, hence not supported by Bifrost.
* ✅ Fully supported by the downstream provider, or internally implemented by Bifrost.

<Note>
  Some operations are not supported by the downstream provider, and their
  internal implementation in Bifrost is optional. 🟡 Like Text completions are
  not supported by Groq, but Bifrost can emulate them internally using the Chat
  Completions API. This feature is disabled by default, but it can be enabled by
  setting `compat.convert_text_to_chat` to `true` in the client configuration.
  We do not promote using such fallbacks, since text completions and chat
  completions are fundamentally different. However, this option is available to
  help users migrating from LiteLLM (which does support these fallbacks).
</Note>

Notes:

## Provider Support Matrix (cont. 5)

* "Models" refers to the list models operation (`/v1/models`).
* "Text" refers to the classic text completion interface (`/v1/completions`).
* "Responses" refers to the OpenAI-style Responses API (`/v1/responses`). Depending on the provider, Bifrost either uses a native responses endpoint or maps to an equivalent chat API.
* "Images" refers to the Image Generation API (`/v1/images/generations`).
* "Image Edit" refers to the Image Edit API (`/v1/images/edits`).
* "Image Variation" refers to the Image Variation API (`/v1/images/variations`).
* TTS corresponds to `/v1/audio/speech` and STT to `/v1/audio/transcriptions`.
* "Files" refers to the Files API operations (`/v1/files`) for uploading, listing, retrieving, and deleting files.
* "Batch" refers to the Batch API operations (`/v1/batches`) for creating, listing, retrieving, canceling, and getting results of batch jobs.
* "Rerank" refers to the Rerank APIs (`/v1/rerank`, `/v1/async/rerank`, `/v1/async/rerank/{job_id}`). See each provider page for model-specific requirements.
* "OCR" refers to the OCR APIs (`/v1/ocr`, `/v1/async/ocr`, `/v1/async/ocr/{job_id}`) for optical character recognition on documents and images.
* "Video" refers to Video API operations for generating, retrieving, downloading, deleting, and listing videos.
* "Video Remix" refers to the video remix operation, which generates a new video by transforming an existing one.
* "Containers" refers to the Containers API operations for creating, listing, retrieving, and deleting containers and container files.
* "Passthrough" refers to the Passthrough API, which forwards requests directly to the provider without Bifrost's transformation layer.
