---
title: "Hugging Face: Speech (Text-to-Speech)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/huggingface.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Hugging Face: Speech (Text-to-Speech)."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-huggingface.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-huggingface-2.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-huggingface-4.md
---

# Hugging Face

> Source: https://docs.getbifrost.ai/providers/supported-providers/huggingface.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Hugging Face: Speech (Text-to-Speech).

## Speech (Text-to-Speech)

For Text-to-Speech (TTS) requests, the implementation differs from a standard pipeline request:

* No Pipeline Tag: The HuggingFaceSpeechRequest struct does not include a pipeline_tag field in the JSON body, even though the model might be tagged as text-to-speech on the Hub.
* Structure:
  ```go theme={null}
  type HuggingFaceSpeechRequest struct {
      Text       string                       `json:"text"`
      Provider   string                       `json:"provider" validate:"required"`
      Model      string                       `json:"model" validate:"required"`
      Parameters *HuggingFaceSpeechParameters `json:"parameters,omitempty"`
  }
  ```
* Implementation: See core/providers/huggingface/speech.go.

## Transcription (Automatic Speech Recognition)

The Transcription implementation (core/providers/huggingface/transcription.go) exhibits a "pattern-breaking" behavior where the request format changes significantly based on the inference provider.

#### 1. hf-inference (Raw Bytes)

When using the standard hf-inference provider, the API expects the raw audio bytes directly in the request body, not a JSON object.

* Content-Type: Audio mime type (e.g., audio/mpeg).
* Body: Raw binary data from request.Input.File.
* Payload Limit: Maximum 2 MB for the raw audio bytes.
* Logic:
  ```go theme={null}
  // core/providers/huggingface/huggingface.go
  if inferenceProvider == hfInference {
      jsonData = request.Input.File // Raw bytes (max 2 MB)
      isHFInferenceAudioRequest = true
  }
  ```
* URL Pattern: /hf-inference/models/{model_name} (no /pipeline/ suffix for ASR).

#### 2. fal-ai (JSON with Base64 Data URI)

When using fal-ai through HuggingFace provider, the API expects a JSON body containing the audio as a base64-encoded Data URI.

* Content-Type: application/json.
* Body: JSON object with audio_url field.
* Audio Format Restriction: Only MP3 (audio/mpeg) is supported. WAV files are rejected.
* Encoding: Audio is base64-encoded and prefixed with a Data URI scheme.
* Logic:
  ```go theme={null}
  // core/providers/huggingface/transcription.go
  encoded = base64.StdEncoding.EncodeToString(request.Input.File)
  mimeType := getMimeTypeForAudioType(utils.DetectAudioMimeType(request.Input.File))
  if mimeType == "audio/wav" {
      return nil, fmt.Errorf("fal-ai provider does not support audio/wav format; please use a different format like mp3 or ogg")
  }
  encoded = fmt.Sprintf("data:%s;base64,%s", mimeType, encoded)
  hfRequest = &HuggingFaceTranscriptionRequest{
      AudioURL: encoded,
  }
  ```

#### Dual Fields in types.go

To support these divergent requirements, the HuggingFaceTranscriptionRequest struct in types.go contains fields for both scenarios, which are used mutually exclusively:

## Transcription (Automatic Speech Recognition) (cont. 1)

```go theme={null}
type HuggingFaceTranscriptionRequest struct {
    Inputs     []byte  `json:"inputs,omitempty"`    // For standard JSON providers (NOT hf-inference raw body)
    AudioURL   string  `json:"audio_url,omitempty"` // For fal-ai (base64 Data URI, MP3 only)
    Provider   *string `json:"provider,omitempty"`
    Model      *string `json:"model,omitempty"`
    Parameters *HuggingFaceTranscriptionRequestParameters `json:"parameters,omitempty"`
}
```

Key Points:

* Inputs: Used when JSON body is sent with raw bytes (most providers except hf-inference and fal-ai).
* AudioURL: Used exclusively for fal-ai, must be a base64-encoded Data URI with MP3 format.
* Note: For hf-inference, the entire request body is raw audio bytes-no JSON structure is used at all.

## Image Generation

The Hugging Face provider supports image generation through multiple inference providers, each with different request formats and capabilities.

## Supported Inference Providers

| Provider | Non-Streaming | Streaming | Notes |
| - | - | - | - |
| hf-inference | ✅ | ❌ | Simple prompt-only format, returns raw image bytes |
| fal-ai | ✅ | ✅ | Full parameter support, supports streaming via Server-Sent Events |
| nebius | ✅ | ❌ | Uses Nebius-specific format with width/height, LoRAs support |
| together | ✅ | ❌ | OpenAI-compatible format |
