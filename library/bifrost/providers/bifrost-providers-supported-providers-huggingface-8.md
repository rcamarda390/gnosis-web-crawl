---
title: "Hugging Face: Model Discovery & Caching"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/huggingface.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Hugging Face: Model Discovery & Caching."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-huggingface.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-huggingface-7.md
---

# Hugging Face

> Source: https://docs.getbifrost.ai/providers/supported-providers/huggingface.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Hugging Face: Model Discovery & Caching.

## Model Discovery & Caching

The provider implements sophisticated model discovery using the Hugging Face Hub API:

### List Models Flow

1. Parallel Queries: Fetches models from multiple inference providers concurrently
2. Filter by Pipeline Tag: Uses pipeline_tag (e.g., text-to-speech, feature-extraction) to determine supported methods
3. Aggregate Results: Combines responses from all providers into a unified list
4. Model ID Format: Returns models as huggingface/{provider}/{model_id}

### Provider Model Mapping Cache

The provider maintains a cache (modelProviderMappingCache) to map Hugging Face model IDs to provider-specific model identifiers:

```go theme={null}
// Example: "meta-llama/Meta-Llama-3-8B-Instruct" -> provider mappings
{
    "cerebras": {
        "ProviderTask": "chat-completion",
        "ProviderModelID": "llama3-8b-8192"
    },
    "groq": {
        "ProviderTask": "chat-completion",
        "ProviderModelID": "llama3-8b-instant"
    }
}
```

Cache Invalidation: On HTTP 404 errors, the cache is cleared and the mapping is re-fetched, then the request is retried with the updated model ID.

## Best Practices

When working with the Hugging Face provider:

1. Check Payload Size: Ensure request bodies are under 2 MB
2. Audio Format: Use MP3 for fal-ai, avoid WAV files
3. Model Aliases: Always specify provider in model string: huggingface/{provider}/{model}
4. Error Handling: Implement retries for 404 errors (cache invalidation scenarios)
5. Provider Selection: Use auto for automatic provider selection based on model capabilities
6. Pipeline Tags: Verify model's pipeline_tag matches your use case (chat, embedding, TTS, ASR)

## File Structure Reference

```
core/providers/huggingface/
├── huggingface.go       # Main provider implementation, HTTP request handling
├── types.go             # All provider-specific types (Request/Response DTOs)
├── utils.go             # Helpers, constants, URL builders, model mapping
├── chat.go              # Chat completion converters (Bifrost ↔ HF)
├── embedding.go         # Embedding converters
├── speech.go            # Text-to-speech converters
├── transcription.go     # Speech-to-text converters
├── models.go            # Model listing and capability detection
├── images.go            # Image generation converters
├── errors.go            # Error handling
└── huggingface_test.go  # Comprehensive test suite
```

Each file follows strict separation of concerns as outlined in the [Adding a Provider](by-subject/bifrost/contributing/bifrost-contributing-adding-a-provider.md) guide.
