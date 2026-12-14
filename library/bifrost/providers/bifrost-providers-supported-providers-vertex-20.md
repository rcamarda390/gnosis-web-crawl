---
title: "Vertex AI: Speech"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/vertex.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Vertex AI: Speech."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-vertex.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-vertex-19.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-vertex-21.md
---

# Vertex AI

> Source: https://docs.getbifrost.ai/providers/supported-providers/vertex.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Vertex AI: Speech.

## Speech

Vertex speech is served by [Cloud Text-to-Speech](https://docs.cloud.google.com/text-to-speech/docs/chirp3-hd) at texttospeech.googleapis.com, not by Vertex AI. It is authenticated with the key's Google credentials (service account JSON, Application Default Credentials or workload identity federation); API keys are not accepted. It serves Chirp 3 HD and the other Google voices.

Gemini TTS models are the exception, see Gemini TTS.

The voice name carries the model and the locale (hi-IN-Chirp3-HD-Erinome), so the request model only selects pricing. Use chirp-3-hd.

```bash theme={null}
curl -X POST http://localhost:8080/v1/audio/speech \
  -H "Content-Type: application/json" \
  -d '{
    "model": "vertex/chirp-3-hd",
    "input": "नमस्ते, आप कैसे हैं?",
    "voice": "hi-IN-Chirp3-HD-Erinome",
    "response_format": "mp3"
  }' --output speech.mp3
```

The same request works on the OpenAI-compatible routes (/openai/v1/audio/speech, and the same path under /litellm, /langchain and /pydanticai). On the GenAI route, send it as a generateContent call with speechConfig to /genai/v1beta/models/vertex/chirp-3-hd:generateContent; the audio comes back as inlineData.

With the OpenAI Python SDK:

```python theme={null}
from openai import OpenAI

client = OpenAI(base_url="http://localhost:8080/openai", api_key="dummy-key")  # use your Bifrost virtual key if the gateway enforces them

audio = client.audio.speech.create(
    model="vertex/chirp-3-hd",
    voice="hi-IN-Chirp3-HD-Erinome",
    input="नमस्ते, आप कैसे हैं?",
    response_format="mp3",
)
audio.write_to_file("speech.mp3")
```

Parameter Mapping

## Speech (cont. 1)

| Bifrost | Cloud Text-to-Speech | Notes |
| - | - | - |
| input | input.text | Input that starts with <speak is sent as input.ssml |
| voice | voice.name | Required. /v1/audio/speech returns a 400 without it |
| language_code | voice.languageCode | Defaults to the locale at the start of the voice name. It must match the voice's locale |
| response_format | audioConfig.audioEncoding | mp3 (default) is MP3, wav is LINEAR16, opus is OGG_OPUS. Any other value returns a 400 |
| speed | audioConfig.speakingRate | - |
| Extra parameter pitch | audioConfig.pitch | Chirp 3 HD voices reject it |
| Extra parameter volume_gain_db | audioConfig.volumeGainDb | - |
| Extra parameter sample_rate_hertz | audioConfig.sampleRateHertz | - |
| Extra parameter effects_profile_id | audioConfig.effectsProfileId | List of strings |

instructions is ignored.

On /v1/audio/speech, extra parameters go at the top level of the request body, next to input and voice:

```json theme={null}
{
  "model": "vertex/chirp-3-hd",
  "input": "नमस्ते, आप कैसे हैं?",
  "voice": "hi-IN-Chirp3-HD-Erinome",
  "volume_gain_db": -6
}
```

## Gemini TTS

Gemini TTS models (gemini-2.5-flash-tts, gemini-2.5-pro-tts and the other gemini-*-tts models) are served by Vertex generateContent, and by streamGenerateContent for stream_format: "sse". They are authenticated like Vertex chat, with an API key or the key's Google credentials, and they return the token usage billing reads.

The request and parameters match the [Gemini provider](by-subject/bifrost/providers/bifrost-providers-supported-providers-gemini.md): a prebuilt voice name such as Kore, optional multi-speaker voices, and response_format of wav (or none, which returns raw 24 kHz PCM).

```bash theme={null}
curl -X POST http://localhost:8080/v1/audio/speech \
  -H "Content-Type: application/json" \
  -d '{
    "model": "vertex/gemini-2.5-flash-tts",
    "input": "Hello there, this is a short test.",
    "voice": "Kore",
    "response_format": "wav"
  }' --output speech.wav
```

The same request works on the OpenAI-compatible routes and on the GenAI route (/genai/v1beta/models/vertex/gemini-2.5-flash-tts:generateContent).
