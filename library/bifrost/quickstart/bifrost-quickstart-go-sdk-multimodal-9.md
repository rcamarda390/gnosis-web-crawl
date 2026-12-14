---
title: "Multimodal Support: Per-Item Parameters"
category: quickstart
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/quickstart/go-sdk/multimodal.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Multimodal Support: Per-Item Parameters."
relates_to:
  - by-subject/bifrost/quickstart/bifrost-quickstart-go-sdk-multimodal.md
  - by-subject/bifrost/quickstart/bifrost-quickstart-go-sdk-multimodal-8.md
---

# Multimodal Support

> Source: https://docs.getbifrost.ai/quickstart/go-sdk/multimodal.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Multimodal Support: Per-Item Parameters.

## Per-Item Parameters

Leave Params nil on an item and it inherits the request-level defaults; set it and that item
alone uses the override — a query embedded with RETRIEVAL_QUERY alongside documents embedded
with RETRIEVAL_DOCUMENT, say.

```go theme={null}
query := "how do I reset my password?"
doc   := "Password reset guide"

resp, err := client.EmbeddingRequest(schemas.NewBifrostContext(ctx, schemas.NoDeadline), &schemas.BifrostEmbeddingRequest{
    Provider: schemas.Gemini,
    Model:    "gemini-embedding-001",
    // Default for every item that does not override it.
    Params: &schemas.EmbeddingParameters{Dimensions: schemas.Ptr(768)},
    Input: []schemas.EmbeddingInputItem{
        {
            Content: schemas.EmbeddingContent{
                {Type: schemas.EmbeddingContentPartTypeText, Text: &query},
            },
            Params: &schemas.EmbeddingParameters{
                TaskType:   schemas.Ptr("RETRIEVAL_QUERY"),
                Dimensions: schemas.Ptr(768),
            },
        },
        {
            Content: schemas.EmbeddingContent{
                {Type: schemas.EmbeddingContentPartTypeText, Text: &doc},
            },
            Params: &schemas.EmbeddingParameters{
                TaskType:   schemas.Ptr("RETRIEVAL_DOCUMENT"),
                Dimensions: schemas.Ptr(256),
            },
        },
    },
})
// resp.Data has one entry per input item, in order.
```

An item that sets Params replaces the request-level params wholesale — the two are not
merged field by field, so repeat any request-level value you still want (as Dimensions is
repeated above). EmbeddingInputItem.EffectiveParams(defaults) returns the params an item will
actually be sent with.

> [!WARNING]
>
> Only providers whose wire format has one parameter block per item can honour this — currently
> Gemini (:batchEmbedContents). Everything else returns a 400 naming the offending item index
> rather than silently ignoring the override.

## Things to know

* Token usage is uneven across multimodal models. Vertex multimodalembedding@001 returns a nil Usage, Titan image-only inputs report zero tokens, and Cohere image tokens live under PromptTokensDetails. Budgets and cost metered on PromptTokens do not see those inputs.
* Semantic cache keys include TaskType, Title and AutoTruncate, so a RETRIEVAL_QUERY request is never served a cached RETRIEVAL_DOCUMENT vector.
* Migrating from the old EmbeddingInput struct: &schemas.EmbeddingInput{Texts: []string{"hello"}} becomes []schemas.EmbeddingInputItem{{Content: schemas.EmbeddingContent{{Type: schemas.EmbeddingContentPartTypeText, Text: &text}}}}. The helpers EmbeddingInput(items).Texts and .TokenIDs flatten the new shape back to the old one when you only need the strings or token IDs.

> [!NOTE]
>
> Check the [Supported Providers](by-subject/bifrost/providers/bifrost-providers-supported-providers-overview.md) page for more information on multimodal capabilities supported by each provider.

## Next Steps

* [Streaming Responses](by-subject/bifrost/quickstart/bifrost-quickstart-go-sdk-streaming.md) - Real-time multimodal processing
* [Tool Calling](by-subject/bifrost/quickstart/bifrost-quickstart-go-sdk-tool-calling.md) - Combine with external tools
* [Provider Configuration](by-subject/bifrost/quickstart/bifrost-quickstart-go-sdk-provider-configuration.md) - Multiple providers for different capabilities
* [Core Features](https://docs.getbifrost.ai/features/) - Advanced Bifrost capabilities
