---
title: "Retries & Fallbacks: Implementation (cont. 1)"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/retries-and-fallbacks.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Retries & Fallbacks: Implementation (cont. 1)."
relates_to:
  - by-subject/bifrost/features/bifrost-features-retries-and-fallbacks.md
  - by-subject/bifrost/features/bifrost-features-retries-and-fallbacks-7.md
  - by-subject/bifrost/features/bifrost-features-retries-and-fallbacks-9.md
---

# Retries & Fallbacks

> Source: https://docs.getbifrost.ai/features/retries-and-fallbacks.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Retries & Fallbacks: Implementation (cont. 1).

## Implementation (cont. 1)

> [tab] Go SDK
>
> ```go theme={null}
> package main
>
> import (
>     "context"
>     "fmt"
>     "github.com/maximhq/bifrost"
>     "github.com/maximhq/bifrost/core/schemas"
> )
>
> func chatWithFallbacks(client *bifrost.Bifrost) {
>     ctx := context.Background()
>
>     response, err := client.ChatCompletionRequest(
>         schemas.NewBifrostContext(ctx, schemas.NoDeadline),
>         &schemas.BifrostChatRequest{
>             Provider: schemas.OpenAI,
>             Model:    "gpt-4o-mini",
>             Input: []schemas.ChatMessage{
>                 {
>                     Role: schemas.ChatMessageRoleUser,
>                     Content: &schemas.ChatMessageContent{
>                         ContentStr: bifrost.Ptr("Explain quantum computing in simple terms"),
>                     },
>                 },
>             },
>             // Fallback chain: OpenAI → Anthropic → Bedrock
>             Fallbacks: []schemas.Fallback{
>                 {Provider: schemas.Anthropic, Model: "claude-3-5-sonnet-20241022"},
>                 {Provider: schemas.Bedrock, Model: "anthropic.claude-3-sonnet-20240229-v1:0"},
>             },
>             Params: &schemas.ChatParameters{
>                 MaxCompletionTokens: bifrost.Ptr(1000),
>                 Temperature:         bifrost.Ptr(0.7),
>             },
>         },
>     )
>
>     if err != nil {
>         fmt.Printf("All providers failed: %v\n", err)
>         return
>     }
>
>     fmt.Printf("Response from %s: %s\n",
>         response.ExtraFields.Provider,
>         *response.Choices[0].BifrostNonStreamResponseChoice.Message.Content.ContentStr)
> }
> ```

## How retries and fallbacks work together

The two mechanisms form a nested resilience loop. Retries run inside each provider attempt; fallbacks run across providers once a provider attempt fails.

```mermaid theme={null}
sequenceDiagram
    participant App
    participant Bifrost
    participant Primary as Primary Provider
    participant FB1 as Fallback 1
    participant FB2 as Fallback 2

    App->>Bifrost: Request (primary + fallbacks)

    rect rgb(220, 235, 250)
        note over Bifrost,Primary: Primary provider attempt (with retries)
        Bifrost->>Primary: Attempt 1
        Primary-->>Bifrost: 401 Unauthorized
        note over Bifrost: Key marked dead, rotate (no backoff)
        Bifrost->>Primary: Attempt 2 (different key)
        Primary-->>Bifrost: 429 Rate Limit
        note over Bifrost: Backoff + rotate key
        Bifrost->>Primary: Attempt 3 (different key)
        Primary-->>Bifrost: 503 Unavailable
        note over Bifrost: Backoff (same key)
        Bifrost->>Primary: Attempt 4
        Primary-->>Bifrost: 503 Unavailable
        note over Bifrost: max_retries exhausted
    end

    rect rgb(235, 250, 220)
        note over Bifrost,FB1: Fallback 1 attempt (with its own retries)
        Bifrost->>FB1: Attempt 1
        FB1-->>Bifrost: 500 Server Error
        note over Bifrost: Backoff
        Bifrost->>FB1: Attempt 2
        FB1-->>Bifrost: ✓ Success
    end

    Bifrost-->>App: Response (from Fallback 1)
```

Key point: each provider in the chain - primary and every fallback - gets its own full max_retries budget. A primary configured with max_retries: 3 and two fallbacks each also configured with max_retries: 3 means up to 12 total attempts before giving up.

> [!NOTE]
>
> The retry budget is set per-provider in network_config. If your fallback providers have different retry configurations, each will use their own settings.
