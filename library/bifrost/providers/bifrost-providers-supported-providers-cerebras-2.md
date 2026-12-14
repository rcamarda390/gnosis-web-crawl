---
title: "Cerebras: 3. Text Completions"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/cerebras.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Cerebras: 3. Text Completions."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-cerebras.md
---

# Cerebras

> Source: https://docs.getbifrost.ai/providers/supported-providers/cerebras.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Cerebras: 3. Text Completions.

## 3. Text Completions

Cerebras supports legacy text completion API:

| Parameter | Mapping |
| - | - |
| prompt | Sent as-is |
| max_tokens | max\_tokens |
| temperature | temperature |
| top_p | top\_p |
| stop | stop sequences |

Response returns choices[].text with completion text.

## 4. Text Completions Streaming

Streaming text completions use same SSE format as chat streaming.

## 5. List Models

Lists available models from Cerebras with capabilities and context length information.

## Unsupported Features

| Feature | Reason |
| - | - |
| Embedding | Not offered by Cerebras API |
| Image Generation | Not offered by Cerebras API |
| Speech/TTS | Not offered by Cerebras API |
| Transcription/STT | Not offered by Cerebras API |
| Batch Operations | Not offered by Cerebras API |
| File Management | Not offered by Cerebras API |

## Caveats

> [accordion] User Field Size Limit
>
> Severity: Low
> Behavior: User field > 64 characters is silently dropped
> Impact: Longer user identifiers are lost
> Code: SanitizeUserField enforces 64-char max
