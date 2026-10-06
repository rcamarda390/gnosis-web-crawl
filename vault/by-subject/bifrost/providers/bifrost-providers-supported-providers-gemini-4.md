---
title: "Google Gemini: Response Conversion"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/gemini.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Google Gemini: Response Conversion."
relates_to: ["bifrost-providers-supported-providers-gemini", "bifrost-providers-supported-providers-gemini-3", "bifrost-providers-supported-providers-gemini-5"]
---

# Google Gemini

> Source: https://docs.getbifrost.ai/providers/supported-providers/gemini.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Google Gemini: Response Conversion.

## Response Conversion

* `finishReason` → `status`: `STOP`/`MAX_TOKENS`/other → `completed` | `SAFETY` → `incomplete`
* Output items conversion:
  * Text parts → `message` field
  * Function calls → `function_call` field
  * Thought content → `reasoning` field
* Usage fields preserved with cache tokens mapped to `*_tokens_details.cached_tokens`

## Streaming

Event structure: Similar to Chat Completions streaming

* `content_part.added` emitted for text and reasoning parts
* Item IDs generated as `msg_{responseID}_item_{outputIndex}`

***

## 3. Speech (Text-to-Speech)

Speech synthesis uses the underlying chat generation endpoint with audio response modality.

## Request Parameters

| Parameter | Transformation |
| - | - |
| `input` | Text to synthesize → `contents[0].parts[0].text` |
| `voice` | Voice name → `generationConfig.speechConfig.voiceConfig.prebuiltVoiceConfig.voiceName` |
| `response_format` | Only "wav" supported (default); auto-converted from PCM |

### Voice Configuration

**Single Voice**:

```json theme={null}
{
  "generationConfig": {
    "responseModalities": ["AUDIO"],
    "speechConfig": {
      "voiceConfig": {
        "prebuiltVoiceConfig": {
          "voiceName": "Chant-Female"
        }
      }
    }
  }
}
```

**Multi-Speaker**:

```json theme={null}
{
  "generationConfig": {
    "responseModalities": ["AUDIO"],
    "speechConfig": {
      "multiSpeakerVoiceConfig": {
        "speakerVoiceConfigs": [
          {
            "speaker": "Character A",
            "voiceConfig": {
              "prebuiltVoiceConfig": {
                "voiceName": "Chant-Female"
              }
            }
          }
        ]
      }
    }
  }
}
```

## Response Conversion

* Audio data extracted from `candidates[0].content.parts[].inlineData`
* **Format conversion**: Gemini returns PCM audio (s16le, 24kHz, mono)
* **Auto-conversion**: PCM → WAV when `response_format: "wav"` (default)
* Raw audio returned if `response_format` is omitted or empty string

### Supported Voices

Common Gemini voices include:

* `Chant-Female` - Female voice
* `Chant-Male` - Male voice
* Additional voices depend on model capabilities

Check model documentation for complete list of supported voices.

***

## 4. Transcriptions (Speech-to-Text)

Transcriptions are implemented as chat completions with audio content and text prompts.

## Request Parameters

| Parameter | Transformation |
| - | - |
| `file` | Audio bytes → `contents[].parts[].inlineData` |
| `prompt` | Instructions → `contents[0].parts[0].text` (defaults to "Generate a transcript of the speech.") |
| `language` | Via `extra_params` (if supported by model) |

## Audio Input Handling

Audio is sent as inline data with auto-detected MIME type:

```json theme={null}
{
  "contents": [
    {
      "parts": [
        {
          "text": "<prompt text>"
        },
        {
          "inlineData": {
            "mimeType": "audio/wav",
            "data": "<base64-encoded-audio>"
          }
        }
      ]
    }
  ]
}
```

<Note>
  Gemini caching works differently from the rest of Bifrost's providers, so the
  `prompt_cache.auto_inject` setting does **not** apply here. Anthropic-style providers
  mark a content block and the cached prefix follows from where the marker sits. Gemini
  instead caches through a server-side `cachedContent` **resource** that you create,
  name, and pass by ID, with its own TTL and billing. There is no per-block marker for
  Bifrost to add, so injecting one would do nothing. Create the resource and pass
  `cachedContent` yourself. See [Prompt caching](/features/prompt-caching) for how the setting behaves
  elsewhere.
</Note>
