---
title: "ElevenLabs: Request Parameters"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/elevenlabs.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use ElevenLabs: Request Parameters."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-elevenlabs.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-elevenlabs-5.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-elevenlabs-7.md
---

# ElevenLabs

> Source: https://docs.getbifrost.ai/providers/supported-providers/elevenlabs.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use ElevenLabs: Request Parameters.

## Request Parameters

| Parameter | Type | Description |
| - | - | - |
| (none) | - | No parameters required |

Returns available models with their capabilities and language support.

## Response Conversion

```json theme={null}
{
  "models": [
    {
      "model_id": "eleven_multilingual_v2",
      "name": "Eleven Multilingual v2",
      "description": "Multilingual speech synthesis",
      "serves_pro_voices": true,
      "token_cost_factor": 1.0,
      "can_do_text_to_speech": true,
      "can_do_voice_conversion": true,
      "can_use_style": true,
      "can_use_speaker_boost": true,
      "languages": [
        {"language_id": "en", "name": "English"},
        {"language_id": "es", "name": "Spanish"}
      ],
      "requires_alpha_access": false,
      "max_characters_request_free_user": 1000,
      "max_characters_request_subscribed_user": 100000,
      "maximum_text_length_per_request": 5000,
      "model_rates": {
        "character_cost_multiplier": 1.0
      }
    }
  ]
}
```

## 5. Real-time Transcription

Open a WebSocket to /v1/realtime?intent=transcription and name a Scribe real-time model in the first session.update: scribe_v2_realtime or scribe_v3_live. Bifrost opens ElevenLabs' /v1/speech-to-text/realtime and translates both directions to OpenAI Realtime transcription events.

```json theme={null}
{
  "type": "session.update",
  "session": {
    "type": "transcription",
    "audio": {
      "input": {
        "format": { "type": "audio/pcm", "rate": 16000 },
        "transcription": { "model": "elevenlabs/scribe_v3_live", "language": "hi" }
      }
    }
  }
}
```

Scribe takes every setting in its connect URL and cannot change one afterwards, so a later session.update can only repeat the settings.

## Session Mapping

| Bifrost Field | Scribe Field | Notes |
| - | - | - |
| audio.input.format | audio_format | audio/pcm at 8000, 16000, 22050, 24000 (default), 44100 or 48000 Hz is pcm_<rate>; audio/pcmu is ulaw_8000. audio/pcma and other types are refused |
| audio.input.turn_detection absent or server_vad | commit_strategy vad | silence_duration_ms becomes vad_silence_threshold_secs |
| audio.input.turn_detection semantic_vad | commit_strategy turn_prediction | |
| audio.input.turn_detection null | commit_strategy manual | The client commits |
| audio.input.transcription.language | language_code | |
| secondary_languages, keyterms, entity_detection, entity_redaction | same names | Lists, sent as repeated parameters |
| include_timestamps, include_language_detection, no_verbatim, filter_background_audio | same names | Sent when true |
| entity_redaction_mode, transcript_edit, keepalive_interval_ms, min_speech_duration_ms, min_silence_duration_ms, vad_threshold | same names | |

The fields below audio.input.transcription are set in the same object as model and language.

## Events

| Client event | Sent to Scribe |
| - | - |
| input_audio_buffer.append | An audio chunk |
| input_audio_buffer.commit | A commit. Refused when no audio was sent since the last commit |
| input_audio_buffer.clear | Nothing. Answered with input_audio_buffer.cleared when no audio was sent since the last commit, and refused otherwise, because Scribe cannot discard audio |

| Scribe | Client event |
| - | - |
| Partial transcript | conversation.item.input_audio_transcription.delta. delta is the finished words that add to what was sent, and transcript is the whole partial text |
| Committed transcript (from a client commit, voice detection or Scribe's time limit) | conversation.item.input_audio_transcription.completed, after input_audio_buffer.committed when Scribe committed the segment itself |
| Error | An error event |

completed.usage is {"type":"duration","seconds":...}: Scribe reports no usage, so Bifrost counts the audio it sent for the segment.

A session that sets session.bifrost.extensions to true also receives bifrost.transcription.words, bifrost.transcription.entities, bifrost.transcription.redacted and bifrost.transcription.edited for the segments that carry them, and bifrost.provider_event for a Scribe frame with no neutral event.
