---
title: "Overview: Text to speech"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/elevenlabs-sdk/overview.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Overview: Text to speech."
relates_to:
  - by-subject/bifrost/integrations/bifrost-integrations-elevenlabs-sdk-overview.md
  - by-subject/bifrost/integrations/bifrost-integrations-elevenlabs-sdk-overview-3.md
---

# Overview

> Source: https://docs.getbifrost.ai/integrations/elevenlabs-sdk/overview.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Overview: Text to speech.

## Text to speech

> [tab] Python
>
> ```python theme={null}
> from elevenlabs.client import ElevenLabs
>
> client = ElevenLabs(
>     api_key="<YOUR-BIFROST-VIRTUAL-KEY>",  # Replace with your actual Bifrost virtual key.
>     base_url="https://gateway.example.com/elevenlabs",
> )
>
> # Text to speech
> audio = client.text_to_speech.convert(
>     voice_id="<VOICE-ID>",
>     text="Hello from Bifrost.",
>     model_id="eleven_v4_turbo",
>     output_format="mp3_44100_128",
> )
> with open("speech.mp3", "wb") as f:
>     for chunk in audio:
>         f.write(chunk)
>
> # Streamed text to speech
> for chunk in client.text_to_speech.stream(
>     voice_id="<VOICE-ID>",
>     text="Hello from Bifrost.",
>     model_id="eleven_v4_turbo",
> ):
>     ...  # play or store the audio chunk
>
> # Model list
> for model in client.models.list():
>     print(model.model_id)
> ```

> [tab] JavaScript
>
> ```javascript theme={null}
> import { writeFile } from "node:fs/promises";
> import { ElevenLabsClient } from "@elevenlabs/elevenlabs-js";
>
> const client = new ElevenLabsClient({
>   apiKey: "<YOUR-BIFROST-VIRTUAL-KEY>", // Replace with your actual Bifrost virtual key.
>   baseUrl: "https://gateway.example.com/elevenlabs",
> });
>
> // Text to speech
> const audio = await client.textToSpeech.convert("<VOICE-ID>", {
>   text: "Hello from Bifrost.",
>   modelId: "eleven_v4_turbo",
>   outputFormat: "mp3_44100_128",
> });
> const chunks = [];
> for await (const chunk of audio) chunks.push(chunk);
> await writeFile("speech.mp3", Buffer.concat(chunks));
>
> // Streamed text to speech
> const stream = await client.textToSpeech.stream("<VOICE-ID>", {
>   text: "Hello from Bifrost.",
>   modelId: "eleven_v4_turbo",
> });
> for await (const chunk of stream) {
>   // play or store the audio chunk
> }
>
> // Model list
> const models = await client.models.list();
> ```

## Scribe realtime

Scribe realtime is wss://<gateway>/elevenlabs/v1/speech-to-text/realtime. The ElevenLabs SDKs open it with speech_to_text.realtime.connect (speechToText.realtime.connect in JavaScript).

```python theme={null}
import asyncio
import base64

from elevenlabs.client import ElevenLabs
from elevenlabs.realtime import AudioFormat, CommitStrategy

client = ElevenLabs(
    api_key="<YOUR-BIFROST-VIRTUAL-KEY>",  # Replace with your actual Bifrost virtual key.
    base_url="https://gateway.example.com/elevenlabs",
)

async def transcribe(pcm_chunks):  # 16-bit mono PCM at 16 kHz, as bytes
    committed = asyncio.Event()
    conn = await client.speech_to_text.realtime.connect({
        "model_id": "scribe_v3_live",
        "audio_format": AudioFormat.PCM_16000,
        "sample_rate": 16000,
        "commit_strategy": CommitStrategy.MANUAL,
        "language_code": "en",
    })

    def on_committed(data):
        print(data["text"])
        committed.set()

    conn.on("committed_transcript", on_committed)
    for chunk in pcm_chunks:
        await conn.send({"audio_base_64": base64.b64encode(chunk).decode(), "sample_rate": 16000})
        await asyncio.sleep(0.1)
    committed.clear()  # Scribe also commits long audio by itself, so wait for the answer to this commit
    await conn.commit()
    await asyncio.wait_for(committed.wait(), timeout=10)  # close() cancels what is still arriving
    await conn.close()
```

What reaches Scribe. model_id is required: a handshake without it is refused with 400. The whole query reaches Scribe as sent, repeated keys such as keyterms included, except token and xi-api-key.
