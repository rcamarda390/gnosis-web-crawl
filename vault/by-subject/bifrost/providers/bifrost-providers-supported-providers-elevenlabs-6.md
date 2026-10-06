---
title: "ElevenLabs: Request Parameters"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/elevenlabs.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use ElevenLabs: Request Parameters."
relates_to: ["bifrost-providers-supported-providers-elevenlabs", "bifrost-providers-supported-providers-elevenlabs-5"]
---

# ElevenLabs

> Source: https://docs.getbifrost.ai/providers/supported-providers/elevenlabs.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use ElevenLabs: Request Parameters.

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

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
