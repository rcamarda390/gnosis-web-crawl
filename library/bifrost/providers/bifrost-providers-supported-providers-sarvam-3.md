---
title: "Sarvam AI: 4. Speech (Text-to-Speech, Bulbul)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/sarvam.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Sarvam AI: 4. Speech (Text-to-Speech, Bulbul)."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-sarvam.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-sarvam-2.md
---

# Sarvam AI

> Source: https://docs.getbifrost.ai/providers/supported-providers/sarvam.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Sarvam AI: 4. Speech (Text-to-Speech, Bulbul).

## 4. Speech (Text-to-Speech, Bulbul)

Sarvam's TTS endpoint is not OpenAI-compatible: it returns JSON with base64-encoded audio in an audios[] array, which Bifrost decodes into raw audio bytes. The streaming endpoint returns raw binary audio chunks, which Bifrost forwards as speech-audio deltas.

### Parameter Mapping

| Bifrost field | Sarvam field | Notes |
| - | - | - |
| input | text | Text to synthesize (required) |
| voice | speaker | e.g. shubh (v3), anushka (v2) |
| speed | pace | Playback speed |
| language_code | target_language_code | BCP-47 Indic code, e.g. hi-IN (required) |

Sarvam-specific fields are read from ExtraParams: pitch, loudness, temperature, speech_sample_rate, output_audio_codec, enable_preprocessing, dict_id, enable_cached_responses.

```bash theme={null}
curl -X POST http://localhost:8080/v1/audio/speech \
  -H "Content-Type: application/json" \
  -d '{
    "model": "sarvam/bulbul:v3",
    "input": "Namaste, aap kaise hain?",
    "voice": "shubh",
    "language_code": "hi-IN"
  }' --output speech.wav
```

> [!NOTE]
>
> target_language_code is required by Sarvam. Pass it as language_code or as an extra field; without it the request is rejected. bulbul:v2 is deprecated upstream; use bulbul:v3.

## 5. Transcription (Speech-to-Text, Saaras/Saarika)

Sarvam's STT endpoint accepts a multipart audio upload and returns a custom response shape that Bifrost maps onto its standard transcription format.

### Response Mapping

| Sarvam field | Bifrost field | Notes |
| - | - | - |
| transcript | text | Transcribed text |
| language_code | language | Detected BCP-47 language |
| timestamps (parallel arrays) | words[] | Flattened into per-word {word, start, end} |
| diarized_transcript.entries | diarized segments | Speaker-attributed segments |

Request fields mode and input_audio_codec are read from ExtraParams; language maps to Sarvam's language_code.

> [!NOTE]
>
> timestamps and diarized_transcript are only returned by Sarvam's Batch speech-to-text API; the synchronous /speech-to-text endpoint used here returns transcript and language_code. Bifrost maps words/diarized segments when present, so the standard path typically populates only text and language.

```bash theme={null}
curl -X POST http://localhost:8080/v1/audio/transcriptions \
  -F "model=sarvam/saaras:v3" \
  -F "file=@speech.wav"
```

## Authentication

Sarvam uses different authentication for chat and voice, but the same API key works for both:

* Chat / Responses: Authorization: Bearer <key>
* Speech / Transcription: api-subscription-key: <key>

Bifrost applies the correct header per operation automatically.

## Configuration

HTTP Settings:

* Base URL: https://api.sarvam.ai (default)
* Chat endpoint: /v2/chat/completions
* Decisions endpoint: /v2/systemone
* Models endpoint: /v2/models
* Voice endpoints: /text-to-speech, /text-to-speech/stream, /speech-to-text

## Caveats

> [accordion] Voice is not OpenAI-compatible
>
> Severity: Low
> Behavior: TTS returns base64 JSON (not raw audio) and STT returns Indic-specific fields.
> Impact: Handled by Bifrost's custom mapping; no action needed by callers beyond passing target_language_code for TTS.

> [accordion] No streaming for transcription
>
> Severity: Low
> Behavior: Sarvam does not offer streaming speech-to-text.
> Impact: TranscriptionStream returns UnsupportedOperationError. TTS streaming is supported via /text-to-speech/stream.

> [accordion] Reasoning models need a larger output budget
>
> Severity: Medium
> Behavior: Reasoning tokens count toward max_tokens. A small cap can leave content empty with finish_reason: "length".
> Impact: Use at least 1024 output tokens for sarvam-105b, glm5.3, glm5.3-flash, and deepseekv4.1-flash-1017, or set reasoning_effort to low.

> [accordion] Model-specific parameter limits
>
> Severity: Low
> Behavior: n > 1 is not supported. stop accepts at most 4 sequences on sarvam-105b and glm5.3. logprobs is rejected on glm5.3. GLM models accept only low, high, and max for reasoning_effort.
> Impact: Requests outside these limits return an upstream 400 error.
