---
title: "ElevenLabs: Timestamps Support"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/elevenlabs.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use ElevenLabs: Timestamps Support."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-elevenlabs.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-elevenlabs-2.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-elevenlabs-4.md
---

# ElevenLabs

> Source: https://docs.getbifrost.ai/providers/supported-providers/elevenlabs.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use ElevenLabs: Timestamps Support.

## Timestamps Support

To get character-level timing alignment, enable with_timestamps:

```json theme={null}
{
  "with_timestamps": true
}
```

When enabled, the endpoint /v1/text-to-speech/{voice_id}/with-timestamps is used and the response includes:

* audio_base64 - Audio data as base64-encoded string
* alignment.character_start_times_seconds - Character start times in seconds
* alignment.character_end_times_seconds - Character end times in seconds
* alignment.characters - Array of characters
* normalized_alignment - Same as alignment but for normalized text

## Response Conversion

### Non-Timestamp Response

```json theme={null}
{
  "audio": "<binary audio data>"
}
```

### Timestamp Response

```json theme={null}
{
  "audio_base64": "<base64 encoded audio>",
  "alignment": {
    "character_start_times_seconds": [0, 0.15, 0.28, ...],
    "character_end_times_seconds": [0.15, 0.28, 0.42, ...],
    "characters": ["H", "e", "l", "l", "o", ...]
  },
  "normalized_alignment": {
    "character_start_times_seconds": [...],
    "character_end_times_seconds": [...],
    "characters": [...]
  }
}
```

## Streaming

Streaming speech returns audio in chunks as they are generated. On /v1/audio/speech with stream_format set to sse, each chunk is an event:

```json theme={null}
{
  "type": "speech.audio.delta",
  "audio": "<base64 audio chunk>"
}
```

Final chunk, which carries the characters the request spoke as usage.input_chars:

```json theme={null}
{
  "type": "speech.audio.done",
  "audio": "",
  "usage": { "input_tokens": 0, "input_chars": 23, "output_tokens": 0, "total_tokens": 0 }
}
```

## 2. Sound Effects (Text-to-Sound)

ElevenLabs sound-effects models (e.g. eleven_text_to_sound_v2) generate sound
effects from a text prompt via the upstream POST /v1/sound-generation API. This
is a different endpoint from text-to-speech and does not use a voice.

Call POST /v1/audio/speech with a sound model — the provider detects a sound
model by its id and routes internally to sound generation, so no separate endpoint
is needed (SDK and transport APIs stay at parity). Because it stays a speech
request, virtual-key governance (provider/model allowlists, budgets, rate limits)
applies to eleven_text_to_sound_v2 like any other model.

## Request Parameters

| Parameter | Mapping | Notes |
| - | - | - |
| input.input | text | The sound-effect description / prompt (required) |
| model | model_id | A sound model, e.g. "eleven_text_to_sound_v2" |
| response_format | Query param output_format | e.g. mp3_22050_32 (raw ElevenLabs formats pass through) |
| extra_params.duration_seconds | duration_seconds | Optional. Clamped to [0.5, 30]. Omit to let the model choose the length |
| extra_params.loop | loop | Optional. Seamless looping (sound models only) |
| extra_params.prompt_influence | prompt_influence | Optional, default 0.3. Clamped to [0, 1] |

> [tab] Gateway
>
> ```bash theme={null}
> curl -X POST http://localhost:8080/v1/audio/speech \
>   -H "Content-Type: application/json" \
>   --output sound-effects.mp3 \
>   -d '{
>     "model": "elevenlabs/eleven_text_to_sound_v2",
>     "input": "glass shattering on concrete",
>     "response_format": "mp3_44100_128",
>     "duration_seconds": 2,
>     "loop": false,
>     "prompt_influence": 0.3
>   }'
> ```
>
> > input is a top-level string here (not a nested object). duration_seconds,
> > loop, and prompt_influence are sent as top-level fields and forwarded as
> > sound-generation parameters. No voice is sent — the provider detects the sound
> > model and skips the voice requirement.

> [tab] Go SDK
>
> ```go theme={null}
> resp, err := client.SpeechRequest(schemas.NewBifrostContext(ctx, schemas.NoDeadline), &schemas.BifrostSpeechRequest{
>     Provider: schemas.Elevenlabs,
>     Model:    "eleven_text_to_sound_v2",
>     Input: &schemas.SpeechInput{
>         Input: "glass shattering on concrete",
>     },
>     Params: &schemas.SpeechParameters{
>         ResponseFormat: schemas.Ptr("mp3_44100_128"),
>         ExtraParams: map[string]interface{}{
>             "duration_seconds": 2,
>             "loop":             false,
>             "prompt_influence": 0.3,
>         },
>     },
> })
> ```
