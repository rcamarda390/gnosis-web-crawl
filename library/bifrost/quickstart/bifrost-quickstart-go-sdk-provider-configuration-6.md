---
title: "Provider Configuration: Store Raw Request/Response"
category: quickstart
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/quickstart/go-sdk/provider-configuration.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Provider Configuration: Store Raw Request/Response."
relates_to:
  - by-subject/bifrost/quickstart/bifrost-quickstart-go-sdk-provider-configuration.md
  - by-subject/bifrost/quickstart/bifrost-quickstart-go-sdk-provider-configuration-5.md
---

# Provider Configuration

> Source: https://docs.getbifrost.ai/quickstart/go-sdk/provider-configuration.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Provider Configuration: Store Raw Request/Response.

## Store Raw Request/Response

Persist the raw provider request and response in the log record without necessarily returning them in the API response. This is orthogonal to the send-back flags - enabling this does not affect what the caller receives, and enabling send-back does not automatically store data in logs. Enable both to do both.

Provider-level default (applies to all requests for this provider):

```go theme={null}
func (a *MyAccount) GetConfigForProvider(provider schemas.ModelProvider) (*schemas.ProviderConfig, error) {
    return &schemas.ProviderConfig{
        NetworkConfig: schemas.DefaultNetworkConfig,
        ConcurrencyAndBufferSize: schemas.DefaultConcurrencyAndBufferSize,
        StoreRawRequestResponse: true,
    }, nil
}
```

Per-request override (overrides the provider default for a single request):

```go theme={null}
ctx := context.Background()
ctx = context.WithValue(ctx, schemas.BifrostContextKeyStoreRawRequestResponse, true) // or false to disable

response, err := client.ChatCompletionRequest(schemas.NewBifrostContext(ctx, schemas.NoDeadline), &schemas.BifrostChatRequest{
    Provider: schemas.OpenAI,
    Model:    "gpt-4o-mini",
    Input:    messages,
})
// Raw data is persisted in the log record.
// ExtraFields.RawRequest/RawResponse are nil unless send-back flags are also enabled.
```

> [!NOTE]
>
> StoreRawRequestResponse only has effect when the logging plugin is active - raw data is written to the log record by the logging plugin. Without it, enabling this flag captures the data but nothing persists it.
>
> StoreRawRequestResponse, SendBackRawRequest, and SendBackRawResponse are orthogonal controls - enabling any one does not imply the others. Enable any combination depending on whether you need raw data in logs, in the response, or both.

## Best Practices

### Performance Considerations

Keys are fetched from your GetKeysForProvider implementation on every request. Ensure your implementation is optimized for speed to avoid adding latency:

```go theme={null}
func (a *MyAccount) GetKeysForProvider(ctx *context.Context, provider schemas.ModelProvider) ([]schemas.Key, error) {
    // ✅ Good: Fast in-memory lookup
    switch provider {
    case schemas.OpenAI:
        return a.cachedOpenAIKeys, nil  // Pre-cached keys
    }

    // ❌ Avoid: Database queries, API calls, complex algorithms
    // This will add latency to every AI request
    // keys := fetchKeysFromDatabase(provider)  // Too slow!
    // return processWithComplexLogic(keys)     // Too slow!

    return nil, fmt.Errorf("provider %s not supported", provider)
}
```

Recommendations:

* Cache keys in memory during application startup
* Use simple switch statements or map lookups
* Avoid database queries, file I/O, or network calls
* Keep complex key processing logic outside the request path

## Next Steps

* [Streaming Responses](by-subject/bifrost/quickstart/bifrost-quickstart-go-sdk-streaming.md) - Real-time response generation
* [Tool Calling](by-subject/bifrost/quickstart/bifrost-quickstart-go-sdk-tool-calling.md) - Enable AI to use external functions
* [Multimodal AI](by-subject/bifrost/quickstart/bifrost-quickstart-go-sdk-multimodal.md) - Process images, audio, and text
* [Core Features](https://docs.getbifrost.ai/features/) - Advanced Bifrost capabilities
