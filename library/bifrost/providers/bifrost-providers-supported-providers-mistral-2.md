---
title: "Mistral: Request Parameters"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/mistral.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Mistral: Request Parameters."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-mistral.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-mistral-3.md
---

# Mistral

> Source: https://docs.getbifrost.ai/providers/supported-providers/mistral.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Mistral: Request Parameters.

## Request Parameters

Mistral supports most OpenAI chat completion parameters with some conversions. For standard OpenAI parameter reference, see [OpenAI Chat Completions](by-subject/bifrost/providers/bifrost-providers-supported-providers-openai.md).

### Parameter Mapping & Conversions

| Parameter | OpenAI | Mistral | Notes |
| - | - | - | - |
| max_completion_tokens | ✅ | max_tokens | Conversion required |
| temperature | ✅ | ✅ | Direct pass-through |
| top_p | ✅ | ✅ | Direct pass-through |
| stop | ✅ | ✅ | Stop sequences |
| tools | ✅ | ✅ | Function definitions |
| tool_choice | String only | String only | Limitations apply |
| user | ✅ | ✅ | Max 64 characters |
| frequency_penalty, presence_penalty | ✅ | ✅ | Direct pass-through |

### Critical Conversions

max\_completion\_tokens → max\_tokens:

```json theme={null}
// Bifrost request
{"max_completion_tokens": 4096}

// Mistral API
{"max_tokens": 4096}
```

Tool Choice Simplification:
Mistral only supports simple string tool choice, not structured constraints:

```json theme={null}
// OpenAI supports specific tool forcing
{"tool_choice": {"type": "function", "function": {"name": "specific_tool"}}}

// Mistral only supports
{"tool_choice": "any"}  // or "none", "auto"
```

### Filtered Parameters

Removed for Mistral compatibility:

* prompt_cache_key - Not supported
* cache_control - Stripped from content blocks
* verbosity - Anthropic-specific
* store - Not supported
* service_tier - Not supported

## Message Conversion

Full OpenAI message support:

* All roles: user, assistant, system, tool, developer
* Content types: text, images, audio, files

## Tool Conversion

Tool definitions supported with constraints:

| Aspect | Support | Notes |
| - | - | - |
| Function definitions | ✅ | Full parameter schema support |
| Tool choice "auto" | ✅ | Default mode |
| Tool choice "any" | ✅ | Requires any tool |
| Tool choice "none" | ✅ | No tools |
| Specific tool forcing | ❌ | Not supported - simplified to "any" |
| Parallel tools | ✅ | Multiple tools in one turn |

Limitation Caveat:

```go theme={null}
// Bifrost allows specifying a specific tool
{
  "tool_choice": {
    "type": "function",
    "function": {"name": "get_weather"}  // ❌ Not supported
  }
}

// Mistral compatibility - converted to generic "any"
{
  "tool_choice": "any"
}
```

## Response Conversion

Standard OpenAI-compatible response:

* choices[].message.content - Response text
* choices[].message.tool_calls - Function calls
* usage - Token counts (prompt\_tokens, completion\_tokens)
* finish_reason - stop, tool\_calls, length

## 2. Responses API

Converted internally to Chat Completions with format transformation:

```
ResponsesRequest → ChatRequest → ChatCompletion → ResponsesResponse
```

Same parameter support and tool handling as Chat Completions.

## 3. Transcription

Mistral provides native audio transcription with streaming support.

## Request Parameters

### Parameter Mapping

| Parameter | Bifrost | Mistral | Notes |
| - | - | - | - |
| file | Binary audio | Multipart form | Converted to multipart |
| model | Model name | model | |
| language | ISO-639-1 | language | Optional language hint |
| prompt | Optional | prompt | Context for recognition |
| response_format | Format type | response\_format | json, text, etc. |
| temperature | float | temperature | Sampling temperature |
| timestamp_granularities | Array | Array field | Segment/word timestamps |

### Multipart Form Structure

Transcription requests are sent as multipart/form-data:

```
--boundary
Content-Disposition: form-data; name="file"; filename="audio.mp3"
[binary audio data]
--boundary
Content-Disposition: form-data; name="model"
voxtral-mini-latest
--boundary
Content-Disposition: form-data; name="language"
en
--boundary--
```
