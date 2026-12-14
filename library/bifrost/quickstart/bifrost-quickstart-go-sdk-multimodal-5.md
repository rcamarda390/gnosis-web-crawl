---
title: "Multimodal Support: Provider support"
category: quickstart
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/quickstart/go-sdk/multimodal.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Multimodal Support: Provider support."
relates_to:
  - by-subject/bifrost/quickstart/bifrost-quickstart-go-sdk-multimodal.md
  - by-subject/bifrost/quickstart/bifrost-quickstart-go-sdk-multimodal-4.md
  - by-subject/bifrost/quickstart/bifrost-quickstart-go-sdk-multimodal-6.md
---

# Multimodal Support

> Source: https://docs.getbifrost.ai/quickstart/go-sdk/multimodal.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Multimodal Support: Provider support.

## Provider support

| Provider / model | Text | Image | Audio | Video | File | Batch (multiple items) | Per-item params | Media sources |
| - | - | - | - | - | - | - | - | - |
| Gemini gemini-embedding-2-preview | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | inline, Files API URI |
| Gemini gemini-embedding-001 | ✅ | ❌ | ❌ | ❌ | ❌ | ✅ | ✅ | — |
| Vertex gemini-embedding-2-preview | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ❌ | inline, gs://, https:// |
| Vertex multimodalembedding@001 | ✅ | ✅ (max 1) | ❌ | ✅ (max 1) | ❌ | ❌ | ❌ | inline, gs:// |
| Vertex text-embedding-005 and other text models | ✅ | ❌ | ❌ | ❌ | ❌ | ✅ | ❌ | — |
| Cohere embed-v4.0 | ✅ | ✅ | ❌ | ❌ | ❌ | ✅ | ❌ | inline |
| Cohere embed-*-v3.0 | ✅ | ✅ (image-only items) | ❌ | ❌ | ❌ | ✅ | ❌ | inline |
| Bedrock amazon.titan-embed-image-v1 | ✅ | ✅ (max 1) | ❌ | ❌ | ❌ | ❌ | ❌ | inline |
| Bedrock amazon.titan-embed-text-v1 / v2:0 | ✅ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | — |
| Bedrock cohere.embed-* | ✅ | ✅ | ❌ | ❌ | ❌ | ✅ | ❌ | inline |
| Bedrock amazon.nova-2-multimodal-embeddings-v1:0 | ✅ | ✅ | ✅ | ✅ | ❌ | ❌ | ❌ | inline, s3:// |
| OpenAI, Azure, Mistral, Parasail and other OpenAI-compatible | ✅ (+ tokens) | ❌ | ❌ | ❌ | ❌ | ✅ | ❌ | — |
| HuggingFace | ✅ | ❌ | ❌ | ❌ | ❌ | ✅ | ❌ | — |

A part the target model cannot carry returns an InvalidRequestError naming the modality. Bifrost never drops a part silently. The per-model rules below are the same as on the HTTP gateway; see the [gateway guide](by-subject/bifrost/quickstart/bifrost-quickstart-gateway-multimodal.md) for the wire-level detail.

## Text Embedding (all providers)

```go theme={null}
text := "a golden retriever playing fetch"
resp, err := client.EmbeddingRequest(schemas.NewBifrostContext(ctx, schemas.NoDeadline), &schemas.BifrostEmbeddingRequest{
    Provider: schemas.Cohere,
    Model:    "embed-v4.0",
    Input: []schemas.EmbeddingInputItem{
        {Content: schemas.EmbeddingContent{{Type: schemas.EmbeddingContentPartTypeText, Text: &text}}},
    },
    Params: &schemas.EmbeddingParameters{
        ExtraParams: map[string]interface{}{"input_type": "search_document"},
    },
})
```

## Gemini

gemini-embedding-2-preview accepts text, image, audio, video and file (PDF) parts in any combination in one item. gemini-embedding-001 is text-only.

* Inline Data is sent as inlineData.
* A URL is sent as fileData.fileUri, which the Gemini API only resolves for [Files API](https://ai.google.dev/gemini-api/docs/files) URIs. Upload large media first, or send it inline. gs:// is rejected on the Gemini provider; use Vertex for Cloud Storage media.
* Multiple items go out as one :batchEmbedContents call. TaskType and Title apply to every entry, and this is the only provider that honours per-item Params.
* documentOcr and audioTrackExtraction go in ExtraParams["embedContentConfig"].

```go theme={null}
audioURL := "https://generativelanguage.googleapis.com/v1beta/files/<file-id>" // from the Files API
text     := "transcript of the audio"
resp, err := client.EmbeddingRequest(schemas.NewBifrostContext(ctx, schemas.NoDeadline), &schemas.BifrostEmbeddingRequest{
    Provider: schemas.Gemini,
    Model:    "gemini-embedding-2-preview",
    Input: []schemas.EmbeddingInputItem{
        {
            Content: schemas.EmbeddingContent{
                {Type: schemas.EmbeddingContentPartTypeText,  Text:  &text},
                {Type: schemas.EmbeddingContentPartTypeAudio, Audio: &schemas.EmbeddingMediaPart{URL: &audioURL}},
            },
        },
    },
})
```

For PDFs, use the file part type with MIMEType: "application/pdf", and enable OCR through embedContentConfig:
