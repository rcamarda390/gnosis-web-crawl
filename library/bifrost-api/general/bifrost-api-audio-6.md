---
title: "Audio: POST /v1/audio/transcriptions: responses (cont. 5)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#audio
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Audio: POST /v1/audio/transcriptions: responses (cont. 5)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-audio.md
  - by-subject/bifrost-api/general/bifrost-api-audio-5.md
---

# Audio

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#audio · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Audio: POST /v1/audio/transcriptions: responses (cont. 5).

## POST /v1/audio/transcriptions: responses (cont. 5)

- type: string. One of: transcript.text.delta, transcript.text.done
- delta: string
- logprobs: array of object
  - token: string
  - logprob: number
  - bytes: array of integer
- text: string
- usage: object
  - type: string. One of: tokens, duration
  - input_tokens: integer
  - input_token_details: object
    - text_tokens: integer
    - audio_tokens: integer
  - output_tokens: integer
  - total_tokens: integer
  - seconds: integer
- extra_fields: BifrostResponseExtraFields. Additional fields included in responses
  - (fields of BifrostResponseExtraFields listed above)

Response 400: Bad request. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError
