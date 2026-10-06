---
title: "Sarvam AI: 3. Speech (Text-to-Speech, Bulbul)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/sarvam.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Sarvam AI: 3. Speech (Text-to-Speech, Bulbul)."
relates_to: ["bifrost-providers-supported-providers-sarvam"]
---

# Sarvam AI

> Source: https://docs.getbifrost.ai/providers/supported-providers/sarvam.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Sarvam AI: 3. Speech (Text-to-Speech, Bulbul).

## 3. Speech (Text-to-Speech, Bulbul)

Sarvam's TTS endpoint is **not** OpenAI-compatible: it returns JSON with base64-encoded audio in an `audios[]` array, which Bifrost decodes into raw audio bytes.

### Parameter Mapping

| Bifrost field | Sarvam field | Notes |
| - | - | - |
| `input` | `text` | Text to synthesize (required) |
| `voice` | `speaker` | e.g. `anushka` (v2), `shubh` (v3) |
| `speed` | `pace` | Playback speed |
| `language_code` | `target_language_code` | BCP-47 Indic code, e.g. `hi-IN` (**required**) |

Sarvam-specific fields are read from `ExtraParams`: `pitch`, `loudness`, `temperature`, `speech_sample_rate`, `output_audio_codec`, `enable_preprocessing`, `dict_id`, `enable_cached_responses`.

```bash theme={null}
curl -X POST http://localhost:8080/v1/audio/speech \
  -H "Content-Type: application/json" \
  -d '{
    "model": "sarvam/bulbul:v2",
    "input": "Namaste, aap kaise hain?",
    "voice": "anushka",
    "target_language_code": "hi-IN"
  }' --output speech.wav
```

<Note>
  `target_language_code` is required by Sarvam. Pass it as `language_code` or as an extra field; without it the request is rejected.
</Note>

***

## 4. Transcription (Speech-to-Text, Saaras/Saarika)

Sarvam's STT endpoint accepts a multipart audio upload and returns a custom response shape that Bifrost maps onto its standard transcription format.

### Response Mapping

| Sarvam field | Bifrost field | Notes |
| - | - | - |
| `transcript` | `text` | Transcribed text |
| `language_code` | `language` | Detected BCP-47 language |
| `timestamps` (parallel arrays) | `words[]` | Flattened into per-word `{word, start, end}` |
| `diarized_transcript.entries` | diarized segments | Speaker-attributed segments |

Request fields `mode` and `input_audio_codec` are read from `ExtraParams`; `language` maps to Sarvam's `language_code`.

<Note>
  `timestamps` and `diarized_transcript` are only returned by Sarvam's **Batch** speech-to-text API; the synchronous `/speech-to-text` endpoint used here returns `transcript` and `language_code`. Bifrost maps `words`/diarized segments when present, so the standard path typically populates only `text` and `language`.
</Note>

```bash theme={null}
curl -X POST http://localhost:8080/v1/audio/transcriptions \
  -F "model=sarvam/saaras:v3" \
  -F "file=@speech.wav"
```

***

## Authentication

Sarvam uses different authentication for chat and voice, but the **same API key** works for both:

* **Chat / Responses**: `Authorization: Bearer <key>`
* **Speech / Transcription**: `api-subscription-key: <key>`

Bifrost applies the correct header per operation automatically.

## Configuration

**HTTP Settings:**

* **Base URL**: `https://api.sarvam.ai` (default)
* **Chat endpoint**: `/v1/chat/completions`
* **Voice endpoints**: `/text-to-speech`, `/speech-to-text`

## Caveats

<Accordion title="Voice is not OpenAI-compatible">
  **Severity**: Low
  **Behavior**: TTS returns base64 JSON (not raw audio) and STT returns Indic-specific fields.
  **Impact**: Handled by Bifrost's custom mapping; no action needed by callers beyond passing `target_language_code` for TTS.
</Accordion>

<Accordion title="No streaming for voice">
  **Severity**: Low
  **Behavior**: Speech and transcription streaming are not offered by Sarvam.
  **Impact**: `SpeechStream` / `TranscriptionStream` return `UnsupportedOperationError`.
</Accordion>

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
