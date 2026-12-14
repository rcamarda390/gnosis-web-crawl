---
title: "Multimodal Support: Cohere"
category: quickstart
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/quickstart/go-sdk/multimodal.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Multimodal Support: Cohere."
relates_to:
  - by-subject/bifrost/quickstart/bifrost-quickstart-go-sdk-multimodal.md
  - by-subject/bifrost/quickstart/bifrost-quickstart-go-sdk-multimodal-6.md
  - by-subject/bifrost/quickstart/bifrost-quickstart-go-sdk-multimodal-8.md
---

# Multimodal Support

> Source: https://docs.getbifrost.ai/quickstart/go-sdk/multimodal.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Multimodal Support: Cohere.

## Cohere

Cohere's API has three mutually exclusive input fields, and Bifrost picks one from the content: texts[] when every item is a single text part, images[] when every item is a single image part, and inputs[] content blocks (Embed v4 only) for anything else, such as text and image in one item.

Images must be inline: a data URI in URL or Data, or raw base64 in Data with MIMEType set. Cohere does not fetch remote URLs. input_type defaults to search_document. EncodingFormat maps to Cohere's embedding_types; when Cohere returns several representations for one input, each is a separate EmbeddingData labelled with its EncodingFormat. Image tokens are reported in Usage.PromptTokensDetails.ImageTokens, not PromptTokens.

```go theme={null}
imageURL := "data:image/jpeg;base64,<base64-encoded-jpeg>"
caption  := "a golden retriever in a park"
resp, err := client.EmbeddingRequest(schemas.NewBifrostContext(ctx, schemas.NoDeadline), &schemas.BifrostEmbeddingRequest{
    Provider: schemas.Cohere,
    Model:    "embed-v4.0",
    Input: []schemas.EmbeddingInputItem{
        {
            Content: schemas.EmbeddingContent{
                {Type: schemas.EmbeddingContentPartTypeText,  Text:  &caption},
                {Type: schemas.EmbeddingContentPartTypeImage, Image: &schemas.EmbeddingMediaPart{URL: &imageURL}},
            },
        },
    },
    Params: &schemas.EmbeddingParameters{
        EncodingFormat: schemas.Ptr("int8"),
        ExtraParams:    map[string]interface{}{"input_type": "search_document"},
    },
})
```

## Bedrock

Bedrock embedding models are routed by family, each with its own wire format and constraints.

Titan. amazon.titan-embed-image-v1 accepts one item with text and at most one image, inline in Data only (a URL is rejected). Dimensions (256, 384 or 1024) maps to embeddingConfig.outputEmbeddingLength. The text models amazon.titan-embed-text-v1 / v2:0 take one item per request; a batch is an InvalidRequestError rather than a collapsed vector.

```go theme={null}
imageData := "data:image/png;base64,<base64-encoded-png>"
text      := "a red square"
resp, err := client.EmbeddingRequest(schemas.NewBifrostContext(ctx, schemas.NoDeadline), &schemas.BifrostEmbeddingRequest{
    Provider: schemas.Bedrock,
    Model:    "amazon.titan-embed-image-v1",
    Input: []schemas.EmbeddingInputItem{
        {
            Content: schemas.EmbeddingContent{
                {Type: schemas.EmbeddingContentPartTypeText,  Text:  &text},
                {Type: schemas.EmbeddingContentPartTypeImage, Image: &schemas.EmbeddingMediaPart{Data: &imageData}},
            },
        },
    },
    Params: &schemas.EmbeddingParameters{Dimensions: schemas.Ptr(384)},
})
```

Cohere on Bedrock. cohere.embed-* models follow the same texts[] / images[] / inputs[] selection as direct Cohere. Image-only requests go out as images[] with input_type defaulting to image, which both Embed v3 and v4 accept; mixed text + image items use inputs[] and need Embed v4.
