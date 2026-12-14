---
title: "ElevenLabs: Core Parameters"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/elevenlabs.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use ElevenLabs: Core Parameters."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-elevenlabs.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-elevenlabs-3.md
---

# ElevenLabs

> Source: https://docs.getbifrost.ai/providers/supported-providers/elevenlabs.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use ElevenLabs: Core Parameters.

## Core Parameters

| Parameter | Mapping | Notes |
| - | - | - |
| input.input | text | The text to convert to speech (required) |
| model | model_id | Model identifier (e.g., "eleven_multilingual_v2") |
| response_format | Query param output_format | Speech format (see Response Format) |

## Voice Configuration

Voice settings are optional and controlled via params:

| Parameter | ElevenLabs Mapping | Default | Range |
| - | - | - | - |
| speed | voice_settings.speed | 1.0 | 0.5-2.0 |
| extra_params.stability | voice_settings.stability | 0.5 | 0-1.0 |
| extra_params.similarity_boost | voice_settings.similarity_boost | 0.75 | 0-1.0 |
| extra_params.use_speaker_boost | voice_settings.use_speaker_boost | true | boolean |
| extra_params.style | voice_settings.style | 0 | 0-1.0 |

## Advanced Parameters

Use extra_params for ElevenLabs-specific TTS features:

> [tab] Gateway
>
> ```bash theme={null}
> curl -X POST http://localhost:8080/v1/audio/speech \
>   -H "Content-Type: application/json" \
>   -d '{
>     "model": "eleven_multilingual_v2",
>     "input": {"input": "Hello, how are you?"},
>     "voice": "21m00Tcm4TlvDq8ikWAM",
>     "response_format": "mp3",
>     "stability": 0.5,
>     "similarity_boost": 0.75,
>     "use_speaker_boost": true,
>     "style": 0,
>     "speed": 1.0,
>     "language_code": "en",
>     "seed": 42,
>     "previous_text": "Context text",
>     "next_text": "Future context",
>     "apply_text_normalization": "auto"
>   }'
> ```

> [tab] Go SDK
>
> ```go theme={null}
> resp, err := client.SpeechRequest(schemas.NewBifrostContext(ctx, schemas.NoDeadline), &schemas.BifrostSpeechRequest{
>     Provider: schemas.Elevenlabs,
>     Model:    "eleven_multilingual_v2",
>     Input: &schemas.SpeechInput{
>         Input: "Hello, how are you?",
>     },
>     Params: &schemas.SpeechParameters{
>         VoiceConfig: &schemas.VoiceConfig{
>             Voice: schemas.Ptr("21m00Tcm4TlvDq8ikWAM"),
>         },
>         Speed: schemas.Ptr(1.0),
>         ResponseFormat: schemas.Ptr("mp3"),
>         ExtraParams: map[string]interface{}{
>             "stability": 0.5,
>             "similarity_boost": 0.75,
>             "use_speaker_boost": true,
>             "style": 0.0,
>             "language_code": "en",
>             "seed": 42,
>             "previous_text": "Context text",
>             "next_text": "Future context",
>             "apply_text_normalization": "auto",
>         },
>     },
> })
> ```

#### Advanced TTS Parameters

## Advanced Parameters (cont. 1)

| Parameter | Type | Description |
| - | - | - |
| language_code | string | Language code (e.g., "en", "es") |
| seed | integer | Reproducible output (0-4294967295) |
| previous_text | string | Previous text context for consistency |
| next_text | string | Next text context for consistency |
| previous_request_ids | string\[] | Previous request IDs for continuity |
| next_request_ids | string\[] | Next request IDs for continuity |
| apply_text_normalization | string | Text normalization mode: "auto", "on", "off" |
| apply_language_text_normalization | boolean | Apply language-specific text normalization |

## Response Format

| Format | Output | Quality | Bitrate |
| - | - | - | - |
| mp3 | MP3 | High | 128 kbps @ 44100 Hz |
| opus | Opus | High | 128 kbps @ 48000 Hz |
| wav | WAV (wav_44100) | Lossless | 16-bit @ 44100 Hz |
| pcm | Raw PCM (pcm_44100), no header | Lossless | 16-bit @ 44100 Hz |

> [!NOTE]
>
> Defaults to MP3 format if not specified. Format is passed via query parameter output_format. A value ElevenLabs names itself, such as pcm_16000, ulaw_8000 or mp3_22050_32, is sent unchanged.
>
> ElevenLabs serves WAV only for a non-streaming request, so wav on a stream or a speech session is raw PCM.
