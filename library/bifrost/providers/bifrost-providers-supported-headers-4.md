---
title: "Request Options: Direct API Key (cont. 1)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-headers.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai snapshot 2026-12-16"
task: "Use Request Options: Direct API Key (cont. 1)."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-headers.md
  - by-subject/bifrost/providers/bifrost-providers-supported-headers-3.md
  - by-subject/bifrost/providers/bifrost-providers-supported-headers-5.md
---

# Request Options

> Source: https://docs.getbifrost.ai/providers/supported-headers.md · Verified against: docs.getbifrost.ai snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Request Options: Direct API Key (cont. 1).

## Direct API Key (cont. 1)

> [!WARNING]
>
> A direct key only replaces the provider credential — it bypasses the key pool: no weighted selection, no rotation or fallback across alternate keys, and no per-key model restrictions. It also takes precedence over every key pin: a matched routing rule's target key_id and the caller's x-bf-api-key-id / x-bf-api-key are not used for the attempt that uses the caller's key. Governance still applies: with a virtual key alongside it, that key's budgets, rate limits, allow-lists, and routing are enforced and the spend counts against its budget. Enable allow_direct_keys only when callers should manage their own provider credentials.

> [!NOTE]
>
> A direct key is used on the first provider of the request's chain, its retries included, and on nothing after it. Every fallback, including one on the same provider with another model, runs on the gateway's configured keys. When the provider refuses the caller's key, Bifrost returns the provider's own error, never its 502 upstream_credentials_exhausted, whatever max_retries is. With a bare model that first provider is whatever routing or [session affinity](by-subject/bifrost/providers/bifrost-providers-session-affinity.md) puts first. Name the provider (openai/gpt-4o) and a session never moves the request away from it. A fallback that serves a request with a direct key does not become the session's provider.

> [!NOTE]
>
> A direct key belongs to one provider, so listing models with one never fans out to every provider. The drop-in model routes list only their own provider (/openai/v1/models lists OpenAI, /anthropic/v1/models Anthropic, /genai/v1beta/models Gemini), and answer 400 when that provider is not configured; x-bf-model-provider names another one. GET /v1/models must name the provider with ?provider=, and a listing across all providers (/v1/models without one, or x-bf-model-provider: all) is refused with 400.

## Direct API Key (cont. 2)

> [tab] Gateway (cURL)
>
> ```bash theme={null}
> curl --location 'http://localhost:8080/v1/chat/completions' \
> --header 'x-bf-direct-key: true' \
> --header 'Authorization: Bearer sk-your-real-openai-key' \
> --header 'Content-Type: application/json' \
> --data '{
>     "model": "openai/gpt-4o-mini",
>     "messages": [{"role": "user", "content": "Hello!"}]
> }'
> ```

> [tab] Go SDK
>
> ```go theme={null}
> ctx := schemas.NewBifrostContext(context.Background(), schemas.NoDeadline)
> ctx.SetValue(schemas.BifrostContextKeyDirectKey, schemas.Key{
>     ID:     "caller-provided",
>     Name:   "caller-provided",
>     Value:  schemas.EnvVar{Val: "sk-your-real-openai-key"},
>     Models: []string{},
>     Weight: 1.0,
> })
>
> response, err := client.ChatCompletionRequest(ctx, &schemas.BifrostChatRequest{
>     Provider: schemas.OpenAI,
>     Model:    "gpt-4o-mini",
>     Input:    messages,
> })
> ```
