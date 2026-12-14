---
title: "OpenRouter: 2. Responses API"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/openrouter.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use OpenRouter: 2. Responses API."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-openrouter.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-openrouter-2.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-openrouter-4.md
---

# OpenRouter

> Source: https://docs.getbifrost.ai/providers/supported-providers/openrouter.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use OpenRouter: 2. Responses API.

## 2. Responses API

OpenRouter's Responses API is handled as a distinct endpoint at /v1/responses. This API is currently in beta on OpenRouter.

Same parameter support as Chat Completions, with requests forwarded directly to the Responses API endpoint without conversion to Chat Completions.

Special Message Handling (gpt-oss vs other models):
For details on how reasoning is handled differently between gpt-oss and other models, see [OpenAI Responses API documentation](by-subject/bifrost/providers/bifrost-providers-supported-providers-openai.md) for the comprehensive explanation of reasoning conversion (summaries vs. content blocks).

## 3. Text Completions

OpenRouter supports legacy text completion format:

| Parameter | Mapping |
| - | - |
| prompt | Direct pass-through |
| max_tokens | max\_tokens |
| temperature, top_p | Direct pass-through |
| stop | Stop sequences |

## 4. List Models

Lists 100+ models available through OpenRouter, including:

* OpenAI (GPT-4, GPT-4 Turbo, etc.)
* Anthropic (Claude 3 family)
* Google (Gemini)
* Meta (Llama)
* Mistral
* And many more

## 5. Embeddings

OpenRouter supports embeddings through their OpenAI-compatible API. This allows you to generate vector embeddings for text using models from various providers.

| Parameter | Mapping |
| - | - |
| input | Direct pass-through (string or array of strings) |
| model | Model ID (e.g., cohere/embed-multilingual-v3.0, amazon/amazon-embeddings-v2) |
| dimensions | Number of dimensions for the output embedding |
| encoding_format | Output format (float or base64) |

Supported Models: OpenRouter supports various embedding models including:

* Cohere (embed-multilingual-v3.0, embed-english-v3.0, etc.)
* Amazon (amazon-embeddings-v2)
* And other providers

The embedding request/response follows the standard OpenAI format.

## Speech (TTS) & Transcription (STT)

> [!NOTE]
>
> Speech and Transcription support for OpenRouter is available in Bifrost v2.0.0 and above.

OpenRouter exposes OpenAI-compatible audio endpoints, so Bifrost routes Speech and Transcription requests the same way it does for OpenAI: /v1/audio/speech for text-to-speech and /v1/audio/transcriptions for speech-to-text.

| Parameter | Mapping |
| - | - |
| model | TTS/STT model ID (e.g., openai/gpt-4o-mini-tts, openai/whisper-1) |
| voice | Required for Speech; voice availability depends on the underlying model |
| response_format | Speech: mp3 or pcm (pcm if omitted). Transcription: json (default) or verbose_json |
| speed | Optional playback speed multiplier for Speech (provider-dependent) |
| language | Optional ISO-639-1 code for Transcription; auto-detected if omitted |

Streaming Speech and Transcription are not supported by the upstream OpenRouter API and return a BifrostError with "unsupported_operation".
