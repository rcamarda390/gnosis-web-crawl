---
title: "ElevenLabs: 6. Speech Session"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/elevenlabs.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use ElevenLabs: 6. Speech Session."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-elevenlabs.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-elevenlabs-6.md
---

# ElevenLabs

> Source: https://docs.getbifrost.ai/providers/supported-providers/elevenlabs.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use ElevenLabs: 6. Speech Session.

## 6. Speech Session

For text that arrives in pieces, open a WebSocket to /v1/audio/speech/stream with a virtual key (x-bf-vk or an sk-bf- bearer token). Bifrost opens ElevenLabs' /v1/text-to-dialogue/stream-input socket, which is the one that serves eleven_v4_turbo.

The first event is speech.config:

```json theme={null}
{
  "type": "speech.config",
  "model": "elevenlabs/eleven_v4_turbo",
  "voice": "21m00Tcm4TlvDq8ikWAM",
  "response_format": "mp3_44100_128",
  "language_code": "hi"
}
```

| Client event | Effect |
| - | - |
| speech.text | Appends text to the current segment |
| speech.flush | Speaks what ElevenLabs holds and closes the segment |
| speech.cancel | Drops pending text and audio. The session stays open and the next text starts a new segment |
| speech.end | Flushes and finishes the session |

| Bifrost event | Meaning |
| - | - |
| speech.session.created | The session is open. Carries the audio format and, for raw formats, the sample rate |
| speech.audio.delta | A base64 audio chunk of a numbered segment. With with_timestamps set in speech.config, it carries the alignment of its characters |
| speech.segment.done | A segment finished |
| speech.cancelled | A cancel was applied |
| speech.audio.done | The session is over. usage.input_chars is the characters of text the session accepted, including text a cancel dropped |

Besides language_code and with_timestamps, speech.config takes enable_logging, stability, clone_strength and pronunciation_dictionary_locators. The socket takes one voice and has no cancel, so a cancel closes it and the next text dials a new one. Bifrost keeps a quiet socket open with ElevenLabs' keep_alive message. A session the client leaves silent for 5 minutes ends with a timeout error.
