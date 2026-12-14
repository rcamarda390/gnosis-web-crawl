---
title: "Parasail: 4. Embeddings"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/parasail.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Parasail: 4. Embeddings."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-parasail.md
---

# Parasail

> Source: https://docs.getbifrost.ai/providers/supported-providers/parasail.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Parasail: 4. Embeddings.

## 4. Embeddings

Parasail's OpenAI-compatible /v1/embeddings endpoint, used through the standard embeddings interface. Accepts a single string or an array of strings, and encoding_format of float or base64.

Embedding models are addressed either by Parasail's own ID or by the underlying HuggingFace ID, for example parasail-bge-m3 or BAAI/bge-m3. Which ones your key can reach comes from /v1/models.

## Unsupported Features

| Feature | Reason |
| - | - |
| Text Completions | Not offered by Parasail API |
| Image Generation | Not offered by Parasail API |
| Speech/TTS | Not offered by Parasail API |
| Transcription/STT | Not offered by Parasail API |
| Batch Operations | Not offered by Parasail API |
| File Management | Not offered by Parasail API |

## Caveats

> [accordion] Cache Control Stripped
>
> Severity: Medium
> Behavior: Cache control directives are removed from messages
> Impact: Prompt caching features don't work
> Code: Stripped during JSON marshaling

> [accordion] Parameter Filtering
>
> Severity: Low
> Behavior: OpenAI-specific parameters filtered out
> Impact: prompt\_cache\_key, verbosity, store removed
> Code: filterOpenAISpecificParameters

> [accordion] User Field Size Limit
>
> Severity: Low
> Behavior: User field > 64 characters silently dropped
> Impact: Longer user identifiers are lost
> Code: SanitizeUserField enforces 64-char max
