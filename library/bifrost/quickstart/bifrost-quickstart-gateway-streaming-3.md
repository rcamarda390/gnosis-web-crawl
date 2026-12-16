---
title: "Streaming Responses: Speech-to-Text Streaming: Real-time Audio Transcription"
category: quickstart
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/quickstart/gateway/streaming.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Streaming Responses: Speech-to-Text Streaming: Real-time Audio Transcription."
relates_to:
  - by-subject/bifrost/quickstart/bifrost-quickstart-gateway-streaming.md
  - by-subject/bifrost/quickstart/bifrost-quickstart-gateway-streaming-2.md
---

# Streaming Responses

> Source: https://docs.getbifrost.ai/quickstart/gateway/streaming.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Streaming Responses: Speech-to-Text Streaming: Real-time Audio Transcription.

## Speech-to-Text Streaming: Real-time Audio Transcription

Stream audio transcription results as they're processed. Get immediate text output for real-time applications or long audio files.

```bash theme={null}
curl --location 'http://localhost:8080/v1/audio/transcriptions' \
--form 'file=@"/path/to/your/audio.mp3"' \
--form 'model="openai/gpt-4o-transcribe"' \
--form 'stream="true"' \
--form 'response_format="json"'
```

Response Format:

```
data: {"text":"Hello"}

data: {"text":" this"}

data: {"text":" is"}

data: {"text":" a sample"}

data: [DONE]
```

Additional options: Add --form 'language="en"' or --form 'prompt="context hint"' for better accuracy.

## Audio Format Support

Speech Synthesis: Supports "response_format": "mp3" (default) and "response_format": "wav"

Transcription Input: Accepts MP3, WAV, M4A, and other common audio formats

> Note: Streaming capabilities vary by provider and model. Check each provider's documentation for specific streaming support and limitations.

## Next Steps

Now that you understand streaming responses, explore these related topics:

### Essential Topics

* [Tool Calling](by-subject/bifrost/quickstart/bifrost-quickstart-gateway-tool-calling.md) - Enable AI models to use external tools and functions
* [Multimodal AI](by-subject/bifrost/quickstart/bifrost-quickstart-gateway-multimodal.md) - Process images, audio, and multimedia content
* [Provider Configuration](by-subject/bifrost/quickstart/bifrost-quickstart-gateway-provider-configuration.md) - Multiple providers for redundancy
* [Integrations](by-subject/bifrost/quickstart/bifrost-quickstart-gateway-integrations.md) - Drop-in compatibility with existing SDKs

### Advanced Topics

* [Core Features](https://docs.getbifrost.ai/features/) - Advanced Bifrost capabilities
* [Architecture](by-subject/bifrost/general/bifrost-architecture.md) - How Bifrost works internally
* [Deployment](https://docs.getbifrost.ai/deployment-guides) - Production setup and scaling
