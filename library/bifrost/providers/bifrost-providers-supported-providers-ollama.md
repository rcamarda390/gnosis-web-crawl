---
title: "Ollama"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/ollama.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Ollama."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-ollama-2.md
---

# Ollama

> Source: https://docs.getbifrost.ai/providers/supported-providers/ollama.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Ollama.

> Ollama API conversion guide - local inference, OpenAI-compatible format, streaming, tool calling, and embeddings

## Overview

Ollama is a local-first, OpenAI-compatible inference engine for running large language models on personal computers or servers. Bifrost delegates to the OpenAI implementation while supporting Ollama's unique configuration requirements. Key characteristics:

* Local-first deployment - Run models locally or on private infrastructure
* OpenAI API compatibility - Identical request/response format
* Full feature support - Chat, text, embeddings, and streaming
* Tool calling - Complete function definition and execution
* Self-hosted - No external API dependency required

### Supported Operations

| Operation | Non-Streaming | Streaming | Endpoint |
| - | - | - | - |
| Chat Completions | ✅ | ✅ | /v1/chat/completions |
| Responses API | ✅ | ✅ | /v1/chat/completions |
| Text Completions | ✅ | ✅ | /v1/completions |
| Embeddings | ✅ | - | /v1/embeddings |
| List Models | ✅ | - | /v1/models |
| Decisions | ✅ | - | /v1/systemone |
| Image Generation | ❌ | ❌ | - |
| Speech (TTS) | ❌ | ❌ | - |
| Transcriptions (STT) | ❌ | ❌ | - |
| Files | ❌ | ❌ | - |
| Batch | ❌ | ❌ | - |

> [!NOTE]
>
> Unsupported Operations (❌): Speech, Transcriptions, Files, and Batch are not supported by the upstream Ollama API. These return UnsupportedOperationError.
>
> Ollama is self-hosted. Ensure you have an Ollama instance running and configured with the correct BaseURL (e.g., http://localhost:11434).

## 1. Chat Completions

## Request Parameters

Ollama supports all standard OpenAI chat completion parameters. For full parameter reference and behavior, see [OpenAI Chat Completions](by-subject/bifrost/providers/bifrost-providers-supported-providers-openai.md).

### Filtered Parameters

Removed for Ollama compatibility:

* prompt_cache_key - Not supported
* verbosity - Anthropic-specific
* store - Not supported
* service_tier - Not supported

Ollama supports all standard OpenAI message types, tools, responses, and streaming formats. For details on message handling, tool conversion, responses, and streaming, refer to [OpenAI Chat Completions](by-subject/bifrost/providers/bifrost-providers-supported-providers-openai.md).

## 2. Responses API

Converted internally to Chat Completions:

```
ResponsesRequest → ChatRequest → ChatCompletion → ResponsesResponse
```

Same parameter support as Chat Completions.

## 3. Text Completions

Ollama supports legacy text completion format:

| Parameter | Mapping |
| - | - |
| prompt | Direct pass-through |
| max_tokens | max\_tokens |
| temperature, top_p | Direct pass-through |
| stop | Stop sequences |

## 4. Embeddings

Ollama supports text embeddings:

| Parameter | Notes |
| - | - |
| input | Text or array of texts |
| model | Embedding model name |
| encoding_format | "float" or "base64" |
| dimensions | Custom output dimensions (optional) |

Response returns embedding vectors with token usage.

## 5. List Models

Lists models currently loaded in Ollama with capabilities and context information.
