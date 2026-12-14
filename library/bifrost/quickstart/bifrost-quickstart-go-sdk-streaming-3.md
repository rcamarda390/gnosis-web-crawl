---
title: "Streaming Responses: Streaming Best Practices"
category: quickstart
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/quickstart/go-sdk/streaming.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Streaming Responses: Streaming Best Practices."
relates_to:
  - by-subject/bifrost/quickstart/bifrost-quickstart-go-sdk-streaming.md
  - by-subject/bifrost/quickstart/bifrost-quickstart-go-sdk-streaming-2.md
---

# Streaming Responses

> Source: https://docs.getbifrost.ai/quickstart/go-sdk/streaming.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Streaming Responses: Streaming Best Practices.

## Streaming Best Practices

### Buffering for Audio

For audio streaming, consider buffering chunks before saving:

```go theme={null}
const bufferSize = 1024 * 1024 // 1MB buffer

var audioBuffer bytes.Buffer
var lastSave time.Time

for chunk := range stream {
	if chunk.BifrostSpeechStreamResponse != nil {
		audioBuffer.Write(chunk.BifrostSpeechStreamResponse.Audio)

		// Save every second or when buffer is full
		if time.Since(lastSave) > time.Second || audioBuffer.Len() > bufferSize {
			// Append to file
			file, err := os.OpenFile("streaming_audio.mp3", os.O_APPEND|os.O_CREATE|os.O_WRONLY, 0644)
			if err == nil {
				file.Write(audioBuffer.Bytes())
				file.Close()
				audioBuffer.Reset()
				lastSave = time.Now()
			}
		}
	}
}
```

### Context and Cancellation

Use context to control streaming duration:

```go theme={null}
ctx, cancel := context.WithTimeout(context.Background(), 30*time.Second)
defer cancel()

stream, err := client.ChatCompletionStreamRequest(schemas.NewBifrostContext(ctx, schemas.NoDeadline), &schemas.BifrostChatRequest{
	// ... your request
})

// Stream will automatically stop after 30 seconds
```

## Voice Options

OpenAI TTS supports these voices:

* alloy - Balanced, natural voice
* echo - Deep, resonant voice
* fable - Expressive, storytelling voice
* onyx - Strong, confident voice
* nova - Bright, energetic voice
* shimmer - Gentle, soothing voice

```go theme={null}
// Different voice example
VoiceConfig: schemas.SpeechVoiceInput{
    Voice: bifrost.Ptr("nova"),
},
```

> Note: Please check each model's documentation to see if it supports the corresponding streaming features. Not all providers support all streaming capabilities.

## Next Steps

* [Tool Calling](by-subject/bifrost/quickstart/bifrost-quickstart-go-sdk-tool-calling.md) - Enable AI to use external functions
* [Multimodal AI](by-subject/bifrost/quickstart/bifrost-quickstart-go-sdk-multimodal.md) - Process images and multimedia content
* [Provider Configuration](by-subject/bifrost/quickstart/bifrost-quickstart-go-sdk-provider-configuration.md) - Multiple providers for redundancy
* [Core Features](https://docs.getbifrost.ai/features/) - Advanced Bifrost capabilities
