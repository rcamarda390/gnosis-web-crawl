---
title: "Test Harness Coverage: Modalities (`8. Criss-Cross`)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/test-harness-coverage.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Test Harness Coverage: Modalities (`8. Criss-Cross`)."
relates_to: ["bifrost-providers-test-harness-coverage", "bifrost-providers-test-harness-coverage-3", "bifrost-providers-test-harness-coverage-5"]
---

# Test Harness Coverage

> Source: https://docs.getbifrost.ai/providers/test-harness-coverage.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Test Harness Coverage: Modalities (`8. Criss-Cross`).

## Modalities (`8. Criss-Cross`)

The harness exercises every non-chat modality across providers via both native `/v1/<modality>` routes and OpenAI / GenAI drop-in shapes. Cells marked `N/A` are not applicable (provider does not expose the modality through Bifrost, or the cell is the provider talking to itself through its own drop-in shape). Cells the harness deliberately skips at run time (encoded as `[SKIP]` in the collection) inherit `N/A` here.

| Modality (route) | OpenAI | Anthropic | Bedrock | Gemini | Vertex | Azure |
| - | - | - | - | - | - | - |
| Embeddings, native (`/v1/embeddings`) | ✅ (`text-embedding-3-small`) | N/A | ✅ (`titan-embed-text-v2`) | ✅ (`gemini-embedding-001`) | ✅ (`text-embedding-005`) | ✅ |
| Embeddings via OpenAI drop-in (`/openai/v1/embeddings`) | N/A | N/A | ✅ | ✅ | ✅ | ✅ |
| Embeddings via GenAI drop-in (`/genai/v1beta/models/{m}:embedContent`) | ✅ | N/A | ✅ | N/A | ✅ | ✅ |
| Audio transcription, native (`/v1/audio/transcriptions`) | ✅ (`whisper-1`) | N/A | N/A | ✅ (`gemini-2.5-flash`) | N/A | ✅ |
| Audio transcription via OpenAI drop-in | N/A | N/A | N/A | ✅ | N/A | ✅ |
| Text-to-speech, native (`/v1/audio/speech`) | ✅ (`tts-1`) | N/A | N/A | N/A | N/A | ✅ |
| Text-to-speech via OpenAI drop-in | N/A | N/A | N/A | N/A | N/A | ✅ |
| Image generation, native (`/v1/images/generations`) | ✅ (`gpt-image-1`) | N/A | ✅ (`titan-image-generator-v2`) | ✅ (`imagen-4.0`) | ✅ (`imagen-4.0`) | ✅ (`gpt-image-2`) |
| Image generation via OpenAI drop-in | N/A | N/A | ✅ | ✅ | ✅ | ✅ |

Folder 8 also contains a `8.6 Feature combinations` sub-folder (26 requests) that exercises tool-calling, vision, JSON/structured-output, and reasoning across the `/v1/chat/completions` × `/openai` × `/anthropic` × `/bedrock` × `/genai` shape grid - these are tabulated in the cross-cutting matrices below.

## Cross-cutting (Bifrost-specific)

These exercise Bifrost's translation layer between provider shapes — every check uses the unified `POST /v1/chat/completions` endpoint with `provider/model` prefix routing.

## Translation-layer matrices (`/v1/chat/completions` with `provider/model` prefix)

Each row is a dedicated `Round N` sub-folder under `12. Backlog Coverage`. The number in parentheses is the count of (provider, model) cells exercised today.

| Matrix | Status |
| - | - |
| Cross-model routing (50 models × 5 providers) | ✅ |
| System message matrix (11) | ✅ |
| Multi-turn matrix (11) | ✅ |
| Streaming matrix (18) | ✅ |
| Stop sequences matrix (11) | ✅ |
| Function calling matrix (19) | ✅ |
| Tool choice forced matrix (13) | ✅ |
| Vision matrix (15) | ✅ |
| PDF input matrix (4) | ✅ |
| Structured output / json\_schema matrix (14) | ✅ |
| Extended / adaptive thinking matrix (6) | ✅ |
| Prompt caching matrix (6) | ✅ |
| Web search matrix (6) | ✅ |
| Code execution matrix (3) | ✅ |

## Drop-in (native-shape) matrices

These exercise the same features but against the *provider-native drop-in* routes (`/openai`, `/anthropic`, `/bedrock`, `/genai`) rather than `/v1/chat/completions`.

| Matrix | Status |
| - | - |
| Drop-in streaming (9) | ✅ |
| Drop-in function calling (9) | ✅ |
| Drop-in vision (8) | ✅ |
| Drop-in structured output (8) | ✅ |

## Umbrella-SDK drop-in shapes

Bifrost exposes umbrella SDK routes that accept the OpenAI / Anthropic / Gemini / Bedrock / Cohere request shape byte-for-byte and dispatch to the right typed provider underneath. Each umbrella has its own smoke folder plus a shared vision matrix.

| Umbrella route | Coverage |
| - | - |
| `/cohere` | Basic chat, streaming, multi-turn, tools, list models (5) |
| `/langchain` | OpenAI / Anthropic / Gemini / Bedrock / Cohere shape chat (5) |
| `/litellm` | OpenAI / Anthropic / Gemini / Bedrock / Cohere shape chat (5) |
| `/pydanticai` | OpenAI / Anthropic / Gemini / Bedrock / Cohere shape chat (5) |
| `/cursor` | OpenAI / Anthropic / Gemini / Bedrock shape chat (4) |
| Drop-in umbrella vision matrix (`/langchain`, `/litellm`, `/pydanticai`, `/cursor` × OpenAI/Anthropic/Gemini shapes) | ✅ (12) |
