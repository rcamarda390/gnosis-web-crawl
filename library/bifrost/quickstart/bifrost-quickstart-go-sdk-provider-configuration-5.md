---
title: "Provider Configuration: Send Back Raw Response (cont. 1)"
category: quickstart
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/quickstart/go-sdk/provider-configuration.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Provider Configuration: Send Back Raw Response (cont. 1)."
relates_to:
  - by-subject/bifrost/quickstart/bifrost-quickstart-go-sdk-provider-configuration.md
  - by-subject/bifrost/quickstart/bifrost-quickstart-go-sdk-provider-configuration-4.md
  - by-subject/bifrost/quickstart/bifrost-quickstart-go-sdk-provider-configuration-6.md
---

# Provider Configuration

> Source: https://docs.getbifrost.ai/quickstart/go-sdk/provider-configuration.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Provider Configuration: Send Back Raw Response (cont. 1).

## Send Back Raw Response (cont. 1)

```go theme={null}
type BifrostChatResponse struct {
	ID                string                     `json:"id"`
	Choices           []BifrostResponseChoice    `json:"choices"`
	Created           int                        `json:"created"` // The Unix timestamp (in seconds).
	Model             string                     `json:"model"`
	Object            string                     `json:"object"` // "chat.completion" or "chat.completion.chunk"
	ServiceTier       string                     `json:"service_tier"`
	SystemFingerprint string                     `json:"system_fingerprint"`
	Usage             *BifrostLLMUsage           `json:"usage"`
	ExtraFields       BifrostResponseExtraFields `json:"extra_fields"`
}

type BifrostResponseExtraFields struct {
	RequestType    RequestType        `json:"request_type"`
	Provider       ModelProvider      `json:"provider"`
	ModelRequested string             `json:"model_requested"`
	Latency        int64              `json:"latency"`     // in milliseconds (for streaming responses this will be each chunk latency, and the last chunk latency will be the total latency)
	ChunkIndex     int                `json:"chunk_index"` // used for streaming responses to identify the chunk index, will be 0 for non-streaming responses
	RawResponse    interface{}        `json:"raw_response,omitempty"`
	CacheDebug     *BifrostCacheMetadata `json:"cache_debug,omitempty"`
}
```

## Send Back Raw Request

Include the original request sent to the provider alongside Bifrost's response. Useful for debugging request transformations and verifying what was actually sent to the provider.

Provider-level default (applies to all requests for this provider):

```go theme={null}
func (a *MyAccount) GetConfigForProvider(provider schemas.ModelProvider) (*schemas.ProviderConfig, error) {
    return &schemas.ProviderConfig{
        NetworkConfig: schemas.DefaultNetworkConfig,
        ConcurrencyAndBufferSize: schemas.DefaultConcurrencyAndBufferSize,
        SendBackRawRequest: true,
    }, nil
}
```

Per-request override (overrides the provider default for a single request):

```go theme={null}
ctx := context.Background()
ctx = context.WithValue(ctx, schemas.BifrostContextKeySendBackRawRequest, true) // or false to suppress

response, err := client.ChatCompletionRequest(schemas.NewBifrostContext(ctx, schemas.NoDeadline), &schemas.BifrostChatRequest{
    Provider: schemas.OpenAI,
    Model:    "gpt-4o-mini",
    Input:    messages,
})

if response.ChatResponse != nil {
    rawReq := response.ChatResponse.ExtraFields.RawRequest // exact JSON sent to the provider
}
```

When enabled, the raw provider request appears in ExtraFields.RawRequest:

```go theme={null}
type BifrostResponseExtraFields struct {
	// ... other fields
	RawRequest     interface{}        `json:"raw_request,omitempty"`
	RawResponse    interface{}        `json:"raw_response,omitempty"`
}
```
