---
title: "Multimodal Support: Gemini (cont. 1)"
category: quickstart
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/quickstart/go-sdk/multimodal.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Multimodal Support: Gemini (cont. 1)."
relates_to:
  - by-subject/bifrost/quickstart/bifrost-quickstart-go-sdk-multimodal.md
  - by-subject/bifrost/quickstart/bifrost-quickstart-go-sdk-multimodal-5.md
  - by-subject/bifrost/quickstart/bifrost-quickstart-go-sdk-multimodal-7.md
---

# Multimodal Support

> Source: https://docs.getbifrost.ai/quickstart/go-sdk/multimodal.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Multimodal Support: Gemini (cont. 1).

## Gemini (cont. 1)

```go theme={null}
pdfData := "data:application/pdf;base64,<base64-encoded-pdf>"
pdfMime := "application/pdf"
resp, err := client.EmbeddingRequest(schemas.NewBifrostContext(ctx, schemas.NoDeadline), &schemas.BifrostEmbeddingRequest{
    Provider: schemas.Gemini,
    Model:    "gemini-embedding-2-preview",
    Input: []schemas.EmbeddingInputItem{
        {
            Content: schemas.EmbeddingContent{
                {Type: schemas.EmbeddingContentPartTypeFile, File: &schemas.EmbeddingMediaPart{Data: &pdfData, MIMEType: &pdfMime}},
            },
        },
    },
    Params: &schemas.EmbeddingParameters{
        ExtraParams: map[string]interface{}{
            "embedContentConfig": map[string]interface{}{"documentOcr": true},
        },
    },
})
```

## Vertex AI

Vertex has three embedding APIs, and Bifrost picks the right one from the model name. Project and region come from the Vertex key configuration.

| Model | Vertex endpoint | Input |
| - | - | - |
| text-embedding-005, text-multilingual-embedding-002 and other text models | :predict | Text only. Multiple items become one instance each. Dimensions → outputDimensionality; TaskType and Title are set per instance; AutoTruncate defaults to true. |
| gemini-embedding-2-preview | :embedContent | Same parts as Gemini, one item per request (a second item is an InvalidRequestError). gs:// URIs are accepted on every media part. |
| multimodalembedding@001 | :predict (multimodal) | One item with any number of text parts, at most one image and at most one video. Audio and file parts are rejected. |

multimodalembedding@001 returns a separate 1408-dimension vector per modality, all in the same embedding space. Image and video URLs must be gs://; inline base64 data URIs are also accepted.

```go theme={null}
imageGCS := "gs://my-bucket/photo.jpg"
text     := "product photo"
resp, err := client.EmbeddingRequest(schemas.NewBifrostContext(ctx, schemas.NoDeadline), &schemas.BifrostEmbeddingRequest{
    Provider: schemas.Vertex,
    Model:    "multimodalembedding@001",
    Input: []schemas.EmbeddingInputItem{
        {
            Content: schemas.EmbeddingContent{
                {Type: schemas.EmbeddingContentPartTypeText,  Text:  &text},
                {Type: schemas.EmbeddingContentPartTypeImage, Image: &schemas.EmbeddingMediaPart{URL: &imageGCS}},
            },
        },
    },
})
// resp.Data[0].Modality == schemas.EmbeddingModalityText
// resp.Data[1].Modality == schemas.EmbeddingModalityImage
// resp.Usage == nil — this model does not report token usage
```

Video is embedded as a sequence of segments. Set VideoConfig on the video part (IntervalSec minimum is 4 seconds) and each segment comes back as its own EmbeddingData with a VideoSegment:

## Vertex AI (cont. 1)

```go theme={null}
videoGCS := "gs://my-bucket/demo.mp4"
text     := "product demo"
resp, err := client.EmbeddingRequest(schemas.NewBifrostContext(ctx, schemas.NoDeadline), &schemas.BifrostEmbeddingRequest{
    Provider: schemas.Vertex,
    Model:    "multimodalembedding@001",
    Input: []schemas.EmbeddingInputItem{
        {
            Content: schemas.EmbeddingContent{
                {Type: schemas.EmbeddingContentPartTypeText, Text: &text},
                {
                    Type:  schemas.EmbeddingContentPartTypeVideo,
                    Video: &schemas.EmbeddingMediaPart{URL: &videoGCS},
                    VideoConfig: &schemas.EmbeddingVideoConfig{
                        StartOffsetSec: schemas.Ptr(0),
                        EndOffsetSec:   schemas.Ptr(16),
                        IntervalSec:    schemas.Ptr(8),
                    },
                },
            },
        },
    },
})
// resp.Data[0]: Modality text
// resp.Data[1]: Modality video, VideoSegment {0, 8}
// resp.Data[2]: Modality video, VideoSegment {8, 16}
```
