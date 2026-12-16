---
title: "Request Options: Skip Key Selection (Go SDK Only)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-headers.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai snapshot 2026-12-16"
task: "Use Request Options: Skip Key Selection (Go SDK Only)."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-headers.md
  - by-subject/bifrost/providers/bifrost-providers-supported-headers-11.md
  - by-subject/bifrost/providers/bifrost-providers-supported-headers-13.md
---

# Request Options

> Source: https://docs.getbifrost.ai/providers/supported-headers.md · Verified against: docs.getbifrost.ai snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Request Options: Skip Key Selection (Go SDK Only).

## Skip Key Selection (Go SDK Only)

Context Key: BifrostContextKeySkipKeySelection\
Header: - (not available via HTTP)\
Type: bool\
Required: No

Skip the key selection process entirely and pass an empty key to the provider. Useful for providers that don't require authentication or when using ambient credentials.

```go theme={null}
ctx := context.Background()
ctx = context.WithValue(ctx, schemas.BifrostContextKeySkipKeySelection, true)

response, err := client.ChatCompletionRequest(schemas.NewBifrostContext(ctx, schemas.NoDeadline), &schemas.BifrostChatRequest{
    Provider: schemas.OpenAI,
    Model:    "gpt-4o-mini",
    Input:    messages,
})
```

## Custom URL Path (Go SDK Only)

Context Key: BifrostContextKeyURLPath\
Header: - (not available via HTTP)\
Type: string\
Required: No

Append a custom path to the provider's base URL. Useful for accessing provider-specific endpoints.

```go theme={null}
ctx := context.Background()
ctx = context.WithValue(ctx, schemas.BifrostContextKeyURLPath, "/custom/endpoint")

response, err := client.ChatCompletionRequest(schemas.NewBifrostContext(ctx, schemas.NoDeadline), &schemas.BifrostChatRequest{
    Provider: schemas.OpenAI,
    Model:    "gpt-4o-mini",
    Input:    messages,
})
```

## Raw Request Body (Go SDK Only)

Context Key: BifrostContextKeyUseRawRequestBody\
Header: - (not available via HTTP)\
Type: bool\
Required: No

Send a raw request body instead of Bifrost's standardized format. The provider receives your payload as-is. You must both enable the context key AND set the RawRequestBody field on your request.

```go theme={null}
// Prepare your raw JSON payload
rawPayload := []byte(`{
    "model": "gpt-4o",
    "messages": [{"role": "user", "content": "Hello!"}],
    "custom_field": "provider-specific-value"
}`)

ctx := context.Background()
ctx = context.WithValue(ctx, schemas.BifrostContextKeyUseRawRequestBody, true)

response, err := client.ChatCompletionRequest(schemas.NewBifrostContext(ctx, schemas.NoDeadline), &schemas.BifrostChatRequest{
    Provider:       schemas.OpenAI,
    Model:          "gpt-4o",
    RawRequestBody: rawPayload,
})
```

> [!NOTE]
>
> When using raw request body, Bifrost bypasses its request conversion and sends
> your payload directly to the provider. You're responsible for ensuring the
> payload matches the provider's expected format.
