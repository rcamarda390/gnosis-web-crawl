---
title: "Multimodal Support: Per-Item Parameters"
category: quickstart
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/quickstart/gateway/multimodal.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Multimodal Support: Per-Item Parameters."
relates_to:
  - by-subject/bifrost/quickstart/bifrost-quickstart-gateway-multimodal.md
  - by-subject/bifrost/quickstart/bifrost-quickstart-gateway-multimodal-8.md
---

# Multimodal Support

> Source: https://docs.getbifrost.ai/quickstart/gateway/multimodal.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Multimodal Support: Per-Item Parameters.

## Per-Item Parameters

Every entry in input may instead be an object carrying its own params, which override the
request-level ones for that entry alone. Use it when the items need *different* parameters —
a query embedded with RETRIEVAL_QUERY alongside documents embedded with
RETRIEVAL_DOCUMENT, say. Plain entries and entries with params can be mixed freely.

```bash theme={null}
curl -X POST http://localhost:8080/v1/embeddings \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemini/gemini-embedding-001",
    "dimensions": 768,
    "input": [
      { "content": [{ "type": "text", "text": "how do I reset my password?" }],
        "params": { "task_type": "RETRIEVAL_QUERY", "dimensions": 768 } },
      { "content": [{ "type": "text", "text": "Password reset guide" }],
        "params": { "task_type": "RETRIEVAL_DOCUMENT", "dimensions": 256 } },
      [ { "type": "text", "text": "a plain entry, using the request-level params" } ]
    ]
  }'
```

An item's params replaces the request-level params rather than merging field by field,
so repeat any request-level value you still want (as dimensions is repeated above).

> [!WARNING]
>
> Only providers whose wire format has one parameter block per item can honour this — currently
> Gemini (:batchEmbedContents). Everything else returns a 400 naming the offending item index
> rather than silently ignoring the override and returning a correct-looking but wrong vector.

Requests arriving on the GenAI drop-in routes (:embedContent, :batchEmbedContents) get the reverse treatment: when every requests[] entry carries the same taskType / outputDimensionality, those are hoisted to request level so the call works against non-Gemini providers too.

## Things to know

* Token usage is uneven across multimodal models. Vertex multimodalembedding@001 returns usage: null, Titan image-only inputs report zero tokens, and Cohere image tokens live under prompt_tokens_details. Budgets and cost metered on prompt_tokens do not see those inputs.
* Semantic cache keys include task_type, title and auto_truncate, so a RETRIEVAL_QUERY request is never served a cached RETRIEVAL_DOCUMENT vector.
* Logs store the full input in a dedicated embedding_input column and render it in the log detail view. Inline media above the large-payload threshold is redacted.

> [!NOTE]
>
> Check the [Supported Providers](by-subject/bifrost/providers/bifrost-providers-supported-providers-overview.md) page for more information on multimodal capabilities supported by each provider.

## Next Steps

Now that you understand multimodal capabilities, explore these related topics:

### Essential Topics

* [Streaming Responses](by-subject/bifrost/quickstart/bifrost-quickstart-gateway-streaming.md) - Real-time multimodal processing
* [Tool Calling](by-subject/bifrost/quickstart/bifrost-quickstart-gateway-tool-calling.md) - Combine with external tools
* [Provider Configuration](by-subject/bifrost/quickstart/bifrost-quickstart-gateway-provider-configuration.md) - Multiple providers for different capabilities
* [Integrations](by-subject/bifrost/quickstart/bifrost-quickstart-gateway-integrations.md) - Drop-in compatibility with existing SDKs

### Advanced Topics

* [Core Features](https://docs.getbifrost.ai/features/) - Advanced Bifrost capabilities
* [Architecture](by-subject/bifrost/general/bifrost-architecture.md) - How Bifrost works internally
* [Deployment](https://docs.getbifrost.ai/deployment-guides) - Production setup and scaling
