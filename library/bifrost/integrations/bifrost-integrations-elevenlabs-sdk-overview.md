---
title: "Overview"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/elevenlabs-sdk/overview.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Overview."
relates_to:
  - by-subject/bifrost/integrations/bifrost-integrations-elevenlabs-sdk-overview-2.md
---

# Overview

> Source: https://docs.getbifrost.ai/integrations/elevenlabs-sdk/overview.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Overview.

> Point the ElevenLabs Python and JavaScript SDKs, or a raw HTTP or WebSocket client, at Bifrost for text to speech, Scribe realtime and the text to dialogue socket.

## Overview

The /elevenlabs integration serves ElevenLabs' own API. An ElevenLabs SDK, or any HTTP or WebSocket client written for ElevenLabs, keeps its request and response shapes: Bifrost forwards each call to ElevenLabs as sent and returns what ElevenLabs answers, and adds virtual key authentication, governance, request logs and cost on the way.

Endpoint: /elevenlabs

### Supported routes

| Route | Notes |
| - | - |
| POST /elevenlabs/v1/text-to-speech/{voice_id} | Text to speech |
| POST /elevenlabs/v1/text-to-speech/{voice_id}/with-timestamps | Audio and alignment as JSON |
| POST /elevenlabs/v1/text-to-speech/{voice_id}/stream | Streamed audio |
| GET /elevenlabs/v1/models | Model list, limited to the models the virtual key allows |
| GET /elevenlabs/v1/speech-to-text/realtime | WebSocket: Scribe realtime |
| GET /elevenlabs/v1/text-to-dialogue/stream-input | WebSocket: text to dialogue |

The rest of the ElevenLabs API, such as voices, history, the speech-to-text REST endpoints and the text-to-dialogue REST endpoints, is not served on /elevenlabs. It is on /elevenlabs_passthrough, which forwards the call as it is under the key's credential.

## Setup

> [tab] Python
>
> ```python {5,6} theme={null}
> from elevenlabs.client import ElevenLabs
>
> # Configure the client to use Bifrost
> client = ElevenLabs(
>     api_key="<YOUR-BIFROST-VIRTUAL-KEY>",  # Replace with your actual Bifrost virtual key.
>     base_url="https://gateway.example.com/elevenlabs",
> )
> ```

> [tab] JavaScript
>
> ```javascript {5,6} theme={null}
> import { ElevenLabsClient } from "@elevenlabs/elevenlabs-js";
>
> // Configure the client to use Bifrost
> const client = new ElevenLabsClient({
>   apiKey: "<YOUR-BIFROST-VIRTUAL-KEY>", // Replace with your actual Bifrost virtual key.
>   baseUrl: "https://gateway.example.com/elevenlabs",
> });
> ```

> [tab] cURL
>
> ```bash theme={null}
> curl -X POST "https://gateway.example.com/elevenlabs/v1/text-to-speech/<VOICE-ID>?output_format=mp3_44100_128" \
>   -H "xi-api-key: <YOUR-BIFROST-VIRTUAL-KEY>" \
>   -H "Content-Type: application/json" \
>   -d '{"text": "Hello from Bifrost.", "model_id": "eleven_v4_turbo"}' \
>   --output speech.mp3
> ```

## Authentication

* The client sends a Bifrost virtual key in the xi-api-key header. It is the only credential header the ElevenLabs SDKs send; they send no Authorization header.
* A value in xi-api-key is recognised as a virtual key only when it starts with sk-bf-.
* The client's key is never forwarded to ElevenLabs. The gateway sends the ElevenLabs provider key it selects, as xi-api-key.
* With client.enforce_auth_on_inference on, a request without a credential is refused with 401. On a WebSocket the refusal is a 401 at the handshake.
