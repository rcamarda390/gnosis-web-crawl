---
title: "Multimodal Support: Transcription Options"
category: quickstart
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/quickstart/go-sdk/multimodal.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Multimodal Support: Transcription Options."
relates_to: ["bifrost-quickstart-go-sdk-multimodal", "bifrost-quickstart-go-sdk-multimodal-3"]
---

# Multimodal Support

> Source: https://docs.getbifrost.ai/quickstart/go-sdk/multimodal.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Multimodal Support: Transcription Options.

## Transcription Options

### Language Specification

Improve transcription accuracy by specifying the source language. This is particularly helpful for non-English audio or when the audio contains technical terms or specific domain vocabulary.

```go theme={null}
response, err := client.TranscriptionRequest(schemas.NewBifrostContext(context.Background(), schemas.NoDeadline), &schemas.BifrostTranscriptionRequest{
	Provider: schemas.OpenAI,
	Model:    "whisper-1",
	Input: &schemas.TranscriptionInput{
		File: audioData,
	},
	Params: &schemas.TranscriptionParameters{
		Language: schemas.Ptr("es"), // Spanish
		Prompt:   schemas.Ptr("This is a Spanish audio recording about technology."),
	},
})
```

### Response Formats

Choose between simple text output or detailed JSON responses with timestamps. The verbose JSON format provides word-level and segment-level timing information, useful for creating subtitles or analyzing speech patterns.

```go theme={null}
// Text only
response, err := client.TranscriptionRequest(schemas.NewBifrostContext(context.Background(), schemas.NoDeadline), &schemas.BifrostTranscriptionRequest{
	Provider: schemas.OpenAI,
	Model:    "whisper-1",
	Input: &schemas.TranscriptionInput{
		File: audioData,
	},
	Params: &schemas.TranscriptionParameters{
		ResponseFormat: schemas.Ptr("text"),
	},
})

// JSON with timestamps
response, err := client.TranscriptionRequest(schemas.NewBifrostContext(context.Background(), schemas.NoDeadline), &schemas.BifrostTranscriptionRequest{
	Provider: schemas.OpenAI,
	Model:    "whisper-1",
	Input: &schemas.TranscriptionInput{
		File: audioData,
	},
	Params: &schemas.TranscriptionParameters{
		ResponseFormat:             schemas.Ptr("verbose_json"),
		TimestampGranularities:     []string{"word", "segment"},
	},
})
```

<Info>
  Check the [Supported Providers](/providers/supported-providers/overview) page for more information on multimodal capabilities supported by each provider.
</Info>

## Next Steps

* **[Streaming Responses](./streaming)** - Real-time multimodal processing
* **[Tool Calling](./tool-calling)** - Combine with external tools
* **[Provider Configuration](./provider-configuration)** - Multiple providers for different capabilities
* **[Core Features](../../features/)** - Advanced Bifrost capabilities

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
