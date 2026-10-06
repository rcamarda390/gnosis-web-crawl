---
title: "ElevenLabs: Notes"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/elevenlabs.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use ElevenLabs: Notes."
relates_to: ["bifrost-providers-supported-providers-elevenlabs", "bifrost-providers-supported-providers-elevenlabs-3", "bifrost-providers-supported-providers-elevenlabs-5"]
---

# ElevenLabs

> Source: https://docs.getbifrost.ai/providers/supported-providers/elevenlabs.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use ElevenLabs: Notes.

## Notes

| Behavior | Detail |
| - | - |
| No voice | Sound models ignore voice; the gateway does not require one for them |
| No streaming | The upstream sound-generation API has no streaming variant |
| Governance | As a speech request, virtual-key allowlists, budgets, and rate limits apply to `eleven_text_to_sound_v2` like any other model |

### Billing

ElevenLabs itself bills sound effects **per generated second**. In Bifrost the
dollar cost is only computed when the model catalog has a pricing entry for it:

* The default pricing datasheet (`getbifrost.ai/datasheet`) does **not** currently
  include `eleven_text_to_sound_v2`, so without extra configuration the request is
  recorded with `cost = 0`.
* To bill it today, add a **pricing override** for the model (works with any
  config store, e.g. SQLite — no Postgres required). The speech cost path
  currently bills on input characters, so an override that sets
  `input_cost_per_character` takes effect immediately, e.g.
  `{"input_cost_per_character":0.00018}`.
* `output_cost_per_second` is the field that will reflect ElevenLabs' real
  per-second pricing, but it only takes effect once the `audio_seconds` wiring
  lands; until then it is recorded but not applied.

***

## 3. Transcription (Speech-to-Text)

## Input Source

Choose one of the following (mutually exclusive):

| Parameter | Type | Description |
| - | - | - |
| `input.file` | bytes | Audio file content (WAV, MP3, etc.) |
| `extra_params.cloud_storage_url` | string | URL to cloud-hosted audio file |

**Error**: Providing both or neither will result in error.

## Core Parameters

| Parameter | Mapping | Description |
| - | - | - |
| `model` | `model_id` | Model identifier (required) |
| `params.language` | `language_code` | Language code (ISO 639-1, e.g., "en") |

## Advanced Parameters

Use `extra_params` for transcription-specific features:

<Tabs>
  <Tab title="Gateway">
    ```bash theme={null}
    curl -X POST http://localhost:8080/v1/audio/transcriptions \
      -F "file=@audio.wav" \
      -F "model=eleven_latest" \
      -F "language_code=en" \
      -F "tag_audio_events=true" \
      -F "num_speakers=2" \
      -F "timestamps_granularity=word" \
      -F "diarize=true" \
      -F "diarization_threshold=0.5" \
      -F "temperature=0.1" \
      -F "seed=42" \
      -F "use_multi_channel=true" \
      -F "webhook=true" \
      -F "webhook_id=webhook-123"
    ```
  </Tab>

  <Tab title="Go SDK">
    ```go theme={null}
    resp, err := client.TranscriptionRequest(schemas.NewBifrostContext(ctx, schemas.NoDeadline), &schemas.BifrostTranscriptionRequest{
        Provider: schemas.Elevenlabs,
        Model:    "eleven_latest",
        Input: &schemas.TranscriptionInput{
            File: audioBytes,
        },
        Params: &schemas.TranscriptionParameters{
            Language: schemas.Ptr("en"),
            ExtraParams: map[string]interface{}{
                "tag_audio_events": true,
                "num_speakers": 2,
                "timestamps_granularity": "word",
                "diarize": true,
                "diarization_threshold": 0.5,
                "temperature": 0.1,
                "seed": 42,
                "use_multi_channel": true,
                "webhook": true,
                "webhook_id": "webhook-123",
            },
        },
    })
    ```
  </Tab>
</Tabs>

#### Transcription Options
