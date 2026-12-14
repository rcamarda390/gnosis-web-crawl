---
title: "BytePlus"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/byteplus.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use BytePlus."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-byteplus-2.md
---

# BytePlus

> Source: https://docs.getbifrost.ai/providers/supported-providers/byteplus.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use BytePlus.

> BytePlus ModelArk conversion guide for Seed chat, streaming, tool calling, reasoning, the Responses API, multimodal embeddings, Seedream image generation and editing, and Seedance video generation

## Overview

BytePlus ModelArk (Ark) is ByteDance's model platform for international customers. Its chat, Responses and image APIs follow the OpenAI shape with extra fields, and video generation runs as async tasks. Bifrost has its own BytePlus implementation that reuses the shared OpenAI converters where the wire format matches. Key characteristics:

* OpenAI-compatible chat. Chat Completions use /api/v3/chat/completions.
* Native Responses API. Requests go to Ark's own /api/v3/responses.
* Reasoning. Reasoning models think by default. Bifrost maps reasoning_effort onto Ark's thinking switch and returns reasoning_content as the message's reasoning.
* Tool calling and vision. Function tools and image_url parts use the OpenAI schema. Vision depends on the model.
* Embeddings. Served by the multimodal embedding endpoint, one upstream call per input item.
* Image generation and editing. Seedream models through /api/v3/images/generations.
* Video generation. Seedance models as async tasks through /api/v3/contents/generations/tasks.

Text-to-speech and speech recognition are a separate BytePlus product with its own key and host, so the BytePlus provider doesn't cover them.

## Supported operations

| Operation | Non-Streaming | Streaming | Endpoint |
| - | - | - | - |
| Chat Completions | ✅ | ✅ | /api/v3/chat/completions |
| Responses API | ✅ | ✅ | /api/v3/responses |
| Embeddings | ✅ | - | /api/v3/embeddings/multimodal |
| List Models | ✅ | - | from key configuration |
| Image Generation | ✅ | ✅ | /api/v3/images/generations |
| Image Edit | ✅ | ✅ | /api/v3/images/generations |
| Video Generation | ✅ | - | /api/v3/contents/generations/tasks |
| Video Retrieve | ✅ | - | GET /api/v3/contents/generations/tasks/{id} |
| Video List | ✅ | - | GET /api/v3/contents/generations/tasks |
| Video Download | ✅ | - | signed URL from the task |
| Video Delete | ✅ | - | DELETE /api/v3/contents/generations/tasks/{id} |
| Text Completions | ❌ | ❌ | - |
| Speech (TTS), Transcriptions (STT) | ❌ | ❌ | - |
| Files, Batch, Count Tokens | ❌ | ❌ | - |
