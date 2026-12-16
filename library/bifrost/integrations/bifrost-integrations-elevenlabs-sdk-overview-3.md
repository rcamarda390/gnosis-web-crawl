---
title: "Overview: Scribe realtime (cont. 1)"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/elevenlabs-sdk/overview.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Overview: Scribe realtime (cont. 1)."
relates_to:
  - by-subject/bifrost/integrations/bifrost-integrations-elevenlabs-sdk-overview.md
  - by-subject/bifrost/integrations/bifrost-integrations-elevenlabs-sdk-overview-2.md
---

# Overview

> Source: https://docs.getbifrost.ai/integrations/elevenlabs-sdk/overview.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Overview: Scribe realtime (cont. 1).

## Scribe realtime (cont. 1)

One request per segment. A segment is the audio from one committed transcript to the next. Each segment is one request against the virtual key's limits and one logged realtime.turn row. Scribe reports no usage, so the segment is priced by the audio seconds the gateway counts from the input_audio_chunk frames: pcm_N is 16-bit mono, ulaw and alaw are 1 byte per sample, and pcm_16000 applies when the query has no audio_format.

Refusals. A refusal (a model the key may not use, a spent request limit or budget, an unknown virtual key) arrives as a Scribe error frame followed by a close, before the refused segment's audio goes upstream. Scribe's own error frames and closes reach the client as they are.

| Status | Error frame message_type | Close code |
| - | - | - |
| 400 | invalid_request | 1007 |
| 401, 403 | auth_error | 1008 |
| 402 | quota_exceeded | 1011 |
| 429 | rate_limited | 1013 |

## Text to dialogue WebSocket

```python theme={null}
import asyncio
import json

import websockets

async def main():
    url = (
        "wss://gateway.example.com/elevenlabs/v1/text-to-dialogue/stream-input"
        "?model_id=eleven_v4_turbo&output_format=pcm_24000"
    )
    headers = {"xi-api-key": "<YOUR-BIFROST-VIRTUAL-KEY>"}  # Replace with your actual Bifrost virtual key.
    async with websockets.connect(url, additional_headers=headers) as ws:
        await ws.send(json.dumps({"voices": ["<VOICE-ID>"], "voice_settings": {"stability": 0.4}}))
        await ws.send(json.dumps({
            "inputs": [{"text": "Hello from a raw client.", "voice_id": "<VOICE-ID>", "new_turn": True}],
        }))
        await ws.send(json.dumps({"flush": True}))
        while True:
            frame = json.loads(await ws.recv())
            if frame.get("is_final_audio_for_turn"):
                break
        await ws.send(json.dumps({"close_socket": True}))
        try:
            while True:
                await ws.recv()
        except websockets.ConnectionClosed:
            pass

asyncio.run(main())
```

The frames are ElevenLabs' own protocol and pass through unchanged. The gateway reads them only to count the text.

* One request per session. The session is admitted when it opens: the model allowlist, budget and request limit are checked once. It is billed on close by the characters of text the client sent in inputs[].text.
* Refusals. A refusal is a {"error": "...", "code": ...} frame followed by a close, as the socket itself reports errors, with the close code as code. A handshake without model_id is refused with 400, and one without a credential with 401 while authentication on inference is enforced.
* Frame size. A frame larger than 1 MiB from the client is refused by the connection limit.

## Next Steps

* [ElevenLabs provider](by-subject/bifrost/providers/bifrost-providers-supported-providers-elevenlabs.md) - Provider configuration and the unified /v1 audio endpoints
* [Virtual Keys](by-subject/bifrost/features/bifrost-features-governance-virtual-keys.md) - Model allowlists, budgets and rate limits
* [What is an integration?](by-subject/bifrost/integrations/bifrost-integrations-what-is-an-integration.md) - How integrations work
