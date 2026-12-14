---
title: "Multimodal Support: Bedrock (cont. 1)"
category: quickstart
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/quickstart/go-sdk/multimodal.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Multimodal Support: Bedrock (cont. 1)."
relates_to:
  - by-subject/bifrost/quickstart/bifrost-quickstart-go-sdk-multimodal.md
  - by-subject/bifrost/quickstart/bifrost-quickstart-go-sdk-multimodal-7.md
  - by-subject/bifrost/quickstart/bifrost-quickstart-go-sdk-multimodal-9.md
---

# Multimodal Support

> Source: https://docs.getbifrost.ai/quickstart/go-sdk/multimodal.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Multimodal Support: Bedrock (cont. 1).

## Bedrock (cont. 1)

Amazon Nova. amazon.nova-2-multimodal-embeddings-v1:0 embeds text, image, audio or video, one modality per item and one item per request. Media comes from inline Data or an s3://bucket/key URL; any other URL is rejected. Nova needs a declared format per media part, derived from MIMEType or the S3 key's extension (png, jpeg, webp, gif; mp3, wav, ogg; mp4, mov, mkv, webm, flv, mpeg, wmv, 3gp). TaskType maps to embeddingPurpose (GENERIC_INDEX default, GENERIC_RETRIEVAL, TEXT_RETRIEVAL, IMAGE_RETRIEVAL, VIDEO_RETRIEVAL, AUDIO_RETRIEVAL, DOCUMENT_RETRIEVAL, CLASSIFICATION, CLUSTERING), Dimensions is 256, 384, 1024 or 3072, and Nova's own knobs ride in ExtraParams: truncationMode (END, START, NONE), detailLevel (STANDARD_IMAGE, DOCUMENT_IMAGE; image parts only) and embeddingMode (video only).

Video returns one audio_video vector by default. With embeddingMode: "AUDIO_VIDEO_SEPARATE" one input returns an audio vector and a video vector:

```go theme={null}
videoS3 := "s3://my-bucket/clips/demo.mp4"
resp, err := client.EmbeddingRequest(schemas.NewBifrostContext(ctx, schemas.NoDeadline), &schemas.BifrostEmbeddingRequest{
    Provider: schemas.Bedrock,
    Model:    "amazon.nova-2-multimodal-embeddings-v1:0",
    Input: []schemas.EmbeddingInputItem{
        {Content: schemas.EmbeddingContent{{Type: schemas.EmbeddingContentPartTypeVideo, Video: &schemas.EmbeddingMediaPart{URL: &videoS3}}}},
    },
    Params: &schemas.EmbeddingParameters{
        TaskType:    schemas.Ptr("VIDEO_RETRIEVAL"),
        ExtraParams: map[string]interface{}{"embeddingMode": "AUDIO_VIDEO_SEPARATE"},
    },
})
// resp.Data[0].Modality == schemas.EmbeddingModalityAudio
// resp.Data[1].Modality == schemas.EmbeddingModalityVideo
```

Nova and Cohere-on-Bedrock report token usage only in a response header, which Bifrost reads into Usage.

## OpenAI-compatible providers

OpenAI, Azure OpenAI, Mistral, Parasail and every other provider that speaks the OpenAI embeddings dialect accept text and tokens parts only, and the two cannot be mixed in one request. Only EncodingFormat and Dimensions are sent on the wire; TaskType, Title and AutoTruncate are not part of the OpenAI format and are not forwarded.

```go theme={null}
tokens := []int{15339, 1917}
resp, err := client.EmbeddingRequest(schemas.NewBifrostContext(ctx, schemas.NoDeadline), &schemas.BifrostEmbeddingRequest{
    Provider: schemas.OpenAI,
    Model:    "text-embedding-3-small",
    Input: []schemas.EmbeddingInputItem{
        {Content: schemas.EmbeddingContent{{Type: schemas.EmbeddingContentPartTypeTokens, Tokens: tokens}}},
    },
    Params: &schemas.EmbeddingParameters{Dimensions: schemas.Ptr(512)},
})
```
