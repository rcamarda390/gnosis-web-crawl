---
title: "Streaming Responses: Speech-to-Text Streaming: Real-time Audio Transcription"
category: quickstart
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/quickstart/gateway/streaming.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Streaming Responses: Speech-to-Text Streaming: Real-time Audio Transcription."
relates_to: ["bifrost-quickstart-gateway-streaming"]
---

# Streaming Responses

> Source: https://docs.getbifrost.ai/quickstart/gateway/streaming.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Streaming Responses: Speech-to-Text Streaming: Real-time Audio Transcription.

## Speech-to-Text Streaming: Real-time Audio Transcription

Stream audio transcription results as they're processed. Get immediate text output for real-time applications or long audio files.

```bash theme={null}
curl --location 'http://localhost:8080/v1/audio/transcriptions' \
--form 'file=@"/path/to/your/audio.mp3"' \
--form 'model="openai/gpt-4o-transcribe"' \
--form 'stream="true"' \
--form 'response_format="json"'
```

**Response Format:**

```
data: {"text":"Hello"}

data: {"text":" this"}

data: {"text":" is"}

data: {"text":" a sample"}

data: [DONE]
```

**Additional options:** Add `--form 'language="en"'` or `--form 'prompt="context hint"'` for better accuracy.

## Audio Format Support

**Speech Synthesis:** Supports `"response_format": "mp3"` (default) and `"response_format": "wav"`

**Transcription Input:** Accepts MP3, WAV, M4A, and other common audio formats

> **Note:** Streaming capabilities vary by provider and model. Check each provider's documentation for specific streaming support and limitations.

## Next Steps

Now that you understand streaming responses, explore these related topics:

### Essential Topics

* **[Tool Calling](./tool-calling)** - Enable AI models to use external tools and functions
* **[Multimodal AI](./multimodal)** - Process images, audio, and multimedia content
* **[Provider Configuration](./provider-configuration)** - Multiple providers for redundancy
* **[Integrations](./integrations)** - Drop-in compatibility with existing SDKs

### Advanced Topics

* **[Core Features](../../features/)** - Advanced Bifrost capabilities
* **[Architecture](../../architecture/)** - How Bifrost works internally
* **[Deployment](../../deployment-guides)** - Production setup and scaling

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
