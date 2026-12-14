---
title: "Soniox: 2. Transcription (Speech-to-Text)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/soniox.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Soniox: 2. Transcription (Speech-to-Text)."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-soniox.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-soniox-3.md
---

# Soniox

> Source: https://docs.getbifrost.ai/providers/supported-providers/soniox.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Soniox: 2. Transcription (Speech-to-Text).

## 2. Transcription (Speech-to-Text)

Soniox transcribes asynchronously. A single Bifrost call uploads the file, creates the job, polls it until it completes (for at most the provider's request timeout), and reads the transcript. The job and the file are then deleted in the background, and a failed delete is only logged. A job that has not finished when the call ends, after a polling timeout or a cancel, is not deleted and stays at Soniox with its file. If Soniox never answers the request that creates the job, such as after a lost connection, nothing is deleted: the file stays at Soniox, and so does the job if it was created.

### Parameter Mapping

| Bifrost Field | Soniox Field | Notes |
| - | - | - |
| model | model | For example stt-async-v6 |
| file | uploaded file | |
| language | language_hints | Sent as a one-element list |
| enable_speaker_diarization, enable_language_identification, client_reference_id (extra params) | same names | |
| prompt, temperature | - | Not used |

### Response Mapping

| Soniox | Bifrost |
| - | - |
| transcript text | text |
| tokens | words. Soniox tokens are sub-word units; a token that starts with whitespace opens a new word |
| token speaker (with diarization) | words[].speaker |
| token language (with language identification) | language |
| job audio_duration_ms | duration and usage with type duration and seconds |

A job that ends with status error is an HTTP 200 from Soniox. Bifrost returns invalid_audio_file as a 400 and any other job failure as a 502.

```bash theme={null}
curl -X POST http://localhost:8080/v1/audio/transcriptions \
  -F "model=soniox/stt-async-v6" \
  -F "file=@speech.wav" \
  -F "language=hi"
```

## 3. Real-time Transcription

Open a WebSocket to /v1/realtime?intent=transcription and name a Soniox real-time model in the first session.update. Bifrost opens Soniox's transcribe-websocket and translates both directions.

```json theme={null}
{
  "type": "session.update",
  "session": {
    "type": "transcription",
    "audio": {
      "input": {
        "format": { "type": "audio/pcm", "rate": 16000 },
        "transcription": { "model": "soniox/stt-rt-v6", "language": "hi" }
      }
    }
  }
}
```

Soniox takes every setting in a start frame and cannot change one afterwards, so a later session.update can only repeat the settings.

## Session Mapping

| Bifrost Field | Soniox Field | Notes |
| - | - | - |
| audio.input.transcription.model | model | stt-rt-v5, stt-rt-v6 |
| audio.input.format | audio_format, sample_rate | audio/pcm (default 24000 Hz) is pcm_s16le; audio/pcmu is mulaw and audio/pcma is alaw, both at 8000 Hz. Other types are refused |
| audio.input.transcription.language | language_hints | Joined with language_hints below |
| audio.input.transcription.prompt | context.text | context.text wins when both are set |
| audio.input.transcription.language_hints, context, enable_speaker_diarization, enable_language_identification, client_reference_id | same names | context takes text and terms |
| audio.input.turn_detection absent, server_vad or semantic_vad | enable_endpoint_detection | silence_duration_ms becomes max_endpoint_delay_ms. Soniox decides where a segment ends |
| audio.input.turn_detection null | endpoint detection off | The client commits |
