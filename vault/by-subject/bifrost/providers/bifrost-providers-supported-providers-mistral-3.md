---
title: "Mistral: Transcription Response"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/mistral.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Mistral: Transcription Response."
relates_to: ["bifrost-providers-supported-providers-mistral", "bifrost-providers-supported-providers-mistral-2"]
---

# Mistral

> Source: https://docs.getbifrost.ai/providers/supported-providers/mistral.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Mistral: Transcription Response.

## Transcription Response

```json theme={null}
{
  "text": "transcribed text",
  "language": "en",
  "duration": 3.5,
  "segments": [
    {
      "id": 0,
      "start": 0.0,
      "end": 1.5,
      "text": "transcribed segment",
      "temperature": 0.0,
      "avg_logprob": -0.45,
      "compression_ratio": 1.2,
      "no_speech_prob": 0.001
    }
  ],
  "words": [
    {
      "word": "transcribed",
      "start": 0.0,
      "end": 0.8
    }
  ]
}
```

## Transcription Streaming

Mistral supports SSE streaming for transcription with custom event types:

| Event Type | Content | Notes |
| - | - | - |
| `transcription.language` | Language code | Language detected |
| `transcription.text.delta` | Text delta | Incremental text |
| `transcription.segment` | Full segment | Complete segment data |
| `transcription.done` | Final usage | Completion with tokens |

***

## 4. Embeddings

Mistral supports text embeddings:

| Parameter | Notes |
| - | - |
| `input` | Text or array of texts |
| `model` | Embedding model name |
| `dimensions` | Custom output dimensions (optional) |
| `encoding_format` | "float" or "base64" |

Response returns embedding vectors with token usage.

***

## 5. OCR

Mistral provides native OCR support for extracting text and content from documents and images via the `mistral-ocr-latest` model.

## Request Parameters

| Parameter | Notes |
| - | - |
| `model` | OCR model name (e.g., `mistral/mistral-ocr-latest`) |
| `document` | Document input - see document types below |
| `include_image_base64` | Return extracted images as base64 |
| `pages` | Specific page indices to process (0-based) |
| `image_limit` | Max images to extract per page |
| `image_min_size` | Minimum image size in pixels to extract |
| `table_format` | Format for extracted tables (e.g., `"markdown"`, `"html"`) |
| `extract_header` | Extract page headers |
| `extract_footer` | Extract page footers |
| `confidence_scores_granularity` | Confidence detail level: `page`, `block`, `word`, or `document` |
| `bbox_annotation_format` | Format for bounding box annotations |
| `document_annotation_format` | Format for document-level annotations |
| `document_annotation_prompt` | Custom prompt for document annotation |

### Document Types

| `type` | Required field | Use case |
| - | - | - |
| `document_url` | `document_url` | PDF URL or base64 data URL |
| `image_url` | `image_url` | Image URL |

***

## 6. List Models

Lists available Mistral models with context length and capabilities.

***

## Unsupported Features

| Feature | Reason |
| - | - |
| Text Completions | Not offered by Mistral API |
| Image Generation | Not yet implemented in Bifrost integration (Mistral API supports this) |
| Speech/TTS | Not offered by Mistral API |
| File Management | Not offered by Mistral API |
| Batch Operations | Not offered by Mistral API |

***

## Caveats

<Accordion title="Cache Control Stripped">
  **Severity**: Medium **Behavior**: Cache control directives removed from
  messages **Impact**: Prompt caching features unavailable **Code**: Stripped
  during JSON marshaling
</Accordion>

<Accordion title="Parameter Filtering">
  **Severity**: Low **Behavior**: OpenAI-specific parameters filtered
  **Impact**: prompt\_cache\_key, verbosity, store removed **Code**:
  filterOpenAISpecificParameters
</Accordion>

<Accordion title="User Field Size Limit">
  **Severity**: Low
  **Behavior**: User field > 64 characters silently dropped
  **Impact**: Longer user identifiers are lost
  **Code**: SanitizeUserField enforces 64-char max
</Accordion>

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
