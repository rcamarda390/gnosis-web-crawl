---
title: "ElevenLabs: Advanced Parameters (cont. 1)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/elevenlabs.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use ElevenLabs: Advanced Parameters (cont. 1)."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-elevenlabs.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-elevenlabs-4.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-elevenlabs-6.md
---

# ElevenLabs

> Source: https://docs.getbifrost.ai/providers/supported-providers/elevenlabs.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use ElevenLabs: Advanced Parameters (cont. 1).

## Advanced Parameters (cont. 1)

| Parameter | Type | Description |
| - | - | - |
| tag_audio_events | boolean | Tag audio events (background noise, music, etc.) |
| num_speakers | integer | Expected number of speakers (for diarization) |
| timestamps_granularity | string | Timestamp level: "none", "word", "character" |
| diarize | boolean | Identify different speakers |
| diarization_threshold | float | Speaker diarization sensitivity (0.0-1.0) |
| file_format | string | Input format: "pcm_s16le_16", "other" |
| temperature | float | Transcription temperature (0.0-1.0) |
| seed | integer | Reproducible transcription |
| use_multi_channel | boolean | Process multi-channel audio separately |
| webhook | boolean | Enable webhook for async processing |
| webhook_id | string | Webhook endpoint ID |
| webhook_metadata | object/string | Additional webhook metadata |
| cloud_storage_url | string | URL to cloud-hosted audio (alternative to file) |

#### Additional Formats

Request multiple output formats simultaneously:

```json theme={null}
{
  "additional_formats": [
    {
      "format": "segmented_json",
      "include_speakers": true,
      "include_timestamps": true,
      "segment_on_silence_longer_than_s": 1.0,
      "max_segment_duration_s": 30.0
    },
    {
      "format": "srt",
      "max_segment_duration_s": 30.0
    }
  ]
}
```

Supported formats: segmented_json, docx, pdf, txt, html, srt

## Response Conversion

### Basic Transcription

```json theme={null}
{
  "transcript": {
    "language_code": "en",
    "language_probability": 0.95,
    "text": "Full transcribed text...",
    "words": [
      {
        "text": "Hello",
        "start": 0.0,
        "end": 0.5,
        "type": "word",
        "speaker_id": "speaker_1",
        "logprob": -0.05
      }
    ]
  }
}
```

### With Diarization

When diarize: true, the response includes speaker identification:

```json theme={null}
{
  "transcript": {
    "text": "Hello how are you?",
    "words": [
      {
        "text": "Hello",
        "speaker_id": "speaker_1"
      },
      {
        "text": "how",
        "speaker_id": "speaker_2"
      }
    ]
  }
}
```

### With Timestamps

Character-level timing when timestamps_granularity: "character":

```json theme={null}
{
  "words": [
    {
      "text": "Hello",
      "characters": [
        {"text": "H", "start": 0.0, "end": 0.1},
        {"text": "e", "start": 0.1, "end": 0.2}
      ]
    }
  ]
}
```

### With Additional Formats

```json theme={null}
{
  "transcript": { ... },
  "additional_formats": [
    {
      "requested_format": "srt",
      "file_extension": "srt",
      "content_type": "text/plain",
      "is_base64_encoded": false,
      "content": "1\n00:00:00,000 --> 00:00:01,000\nHello\n\n2\n..."
    }
  ]
}
```

### Usage

usage is {"type": "duration", "seconds": ...}, taken from the audio_duration_secs ElevenLabs reports: the audio it transcribed, trailing silence included. A multichannel transcript adds up its channels. A response that carries no audio_duration_secs has no usage.

## Caveats

> [accordion] Voice ID Required
>
> Severity: High
> Behavior: Voice ID must be provided for TTS requests
> Impact: Request fails without voice configuration
> Code: elevenlabs.go:198-208

> [accordion] File or URL Required for Transcription
>
> Severity: High
> Behavior: Either file or cloud_storage_url must be provided (not both)
> Impact: Request fails with ambiguous input
> Code: elevenlabs.go:471-478

> [accordion] Audio Format Conversion
>
> Severity: Low
> Behavior: Response formats (MP3, Opus, WAV) mapped via format string
> Impact: Format parameter passed as query string to endpoint
> Code: elevenlabs.go:712-715, utils.go:5-35

> [accordion] Timestamps as Separate Endpoint
>
> Severity: Low
> Behavior: Timestamp requests use /with-timestamps endpoint variant
> Impact: Switches endpoint based on with_timestamps flag
> Code: elevenlabs.go:195-205

> [accordion] Multipart Form Data for Transcription
>
> Severity: Low
> Behavior: Transcription uses multipart/form-data, not JSON
> Impact: File and parameters sent as form fields
> Code: elevenlabs.go:480-690

## 4. List Models
