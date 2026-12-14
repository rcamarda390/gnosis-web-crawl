---
title: "Multimodal Support: Transcription Options"
category: quickstart
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/quickstart/go-sdk/multimodal.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Multimodal Support: Transcription Options."
relates_to:
  - by-subject/bifrost/quickstart/bifrost-quickstart-go-sdk-multimodal.md
  - by-subject/bifrost/quickstart/bifrost-quickstart-go-sdk-multimodal-3.md
  - by-subject/bifrost/quickstart/bifrost-quickstart-go-sdk-multimodal-5.md
---

# Multimodal Support

> Source: https://docs.getbifrost.ai/quickstart/go-sdk/multimodal.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Multimodal Support: Transcription Options.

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

## Multimodal Embeddings

Bifrost supports multimodal embeddings — generating vector representations that capture text, images, audio, video, and documents together. The Input field on BifrostEmbeddingRequest is a []EmbeddingInputItem; each item's Content is an EmbeddingContent, a slice of typed parts, and all the parts in one item produce one vector.

```go theme={null}
type EmbeddingInputItem struct {
    Content EmbeddingContent     // []EmbeddingContentPart
    Params  *EmbeddingParameters // optional per-item override
}

type EmbeddingContentPart struct {
    Type        EmbeddingContentPartType // text | image | audio | video | file | tokens
    Text        *string
    Image       *EmbeddingMediaPart
    Audio       *EmbeddingMediaPart
    File        *EmbeddingMediaPart
    Video       *EmbeddingMediaPart
    VideoConfig *EmbeddingVideoConfig    // video parts only
    Tokens      []int
}

type EmbeddingMediaPart struct {
    Data     *string // inline base64 data URI (or raw base64 with MIMEType set)
    URL      *string // provider-resolvable reference; accepted schemes vary per provider
    MIMEType *string
    Filename *string
}
```

Exactly one modality field must be set per part, and a media part must set exactly one of Data or URL. ValidateEmbeddingInput runs before dispatch, so a malformed part fails before any plugin or provider sees it.

EmbeddingParameters carries the request-level defaults: EncodingFormat, Dimensions, TaskType, Title, AutoTruncate, plus ExtraParams for provider-specific fields that are forwarded as-is.

## Response fields

EmbeddingData gained three optional fields, set only when the provider needs them:

| Field | Description |
| - | - |
| Modality | text, image, audio, video or audio_video. Set when a provider returns separate vectors per modality (Vertex multimodalembedding@001, Nova). |
| VideoSegment | {StartOffsetSec, EndOffsetSec} on video vectors that cover a slice of the clip. |
| EncodingFormat | Which representation this vector is, when a provider returns several for one input (Cohere embedding_types). |

EncodingFormat: "base64" works on every provider; where the model has no native base64 output Bifrost encodes the float vector as little-endian float32 base64.
