---
title: "Request Options: API Key Selection"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-headers.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai snapshot 2026-12-16"
task: "Use Request Options: API Key Selection."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-headers.md
  - by-subject/bifrost/providers/bifrost-providers-supported-headers-2.md
  - by-subject/bifrost/providers/bifrost-providers-supported-headers-4.md
---

# Request Options

> Source: https://docs.getbifrost.ai/providers/supported-headers.md · Verified against: docs.getbifrost.ai snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Request Options: API Key Selection.

## API Key Selection

Bifrost supports selecting a specific key by ID or name. When both are present, ID takes priority.

A key pinned with x-bf-api-key-id or x-bf-api-key applies only to the first provider of the chain, its retries included. That is whichever provider your configuration put first: the requested provider, a routing rule, virtual key weights, the adaptive load balancer, a circuit breaker redirect or the session. Bifrost never changes the provider for a pin. If that provider has no key with that id or name, or the key does not serve the model, the attempt fails key selection without calling the provider, and the fallbacks run. Fallbacks never carry the caller's pin; each uses its own key_id or picks a key normally. A routing rule's key pin overrides the caller's, and a direct key (x-bf-direct-key) overrides both.

#### By ID

Context Key: BifrostContextKeyAPIKeyID
Header: x-bf-api-key-id
Type: string
Required: No

Explicitly select a key by its unique ID. Takes priority over name selection when both are provided.

> [tab] Gateway (cURL)
>
> ```bash theme={null}
> curl --location 'http://localhost:8080/v1/chat/completions' \
> --header 'x-bf-api-key-id: key-uuid-1234' \
> --header 'Content-Type: application/json' \
> --data '{
>     "model": "openai/gpt-4o-mini",
>     "messages": [{"role": "user", "content": "Hello!"}]
> }'
> ```

> [tab] Go SDK
>
> ```go theme={null}
> ctx := context.Background()
> ctx = context.WithValue(ctx, schemas.BifrostContextKeyAPIKeyID, "key-uuid-1234")
>
> response, err := client.ChatCompletionRequest(schemas.NewBifrostContext(ctx, schemas.NoDeadline), &schemas.BifrostChatRequest{
> Provider: schemas.OpenAI,
> Model: "gpt-4o-mini",
> Input: messages,
> })
>
> ```

#### By Name

Context Key: BifrostContextKeyAPIKeyName
Header: x-bf-api-key
Type: string
Required: No

Explicitly select a named API key from your configured keys.

## API Key Selection (cont. 1)

> [tab] Gateway (cURL)
>
> ```bash theme={null}
> curl --location 'http://localhost:8080/v1/chat/completions' \
> --header 'x-bf-api-key: premium-key' \
> --header 'Content-Type: application/json' \
> --data '{
>     "model": "openai/gpt-4o-mini",
>     "messages": [{"role": "user", "content": "Hello!"}]
> }'
> ```

> [tab] Go SDK
>
> ```go theme={null}
> ctx := context.Background()
> ctx = context.WithValue(ctx, schemas.BifrostContextKeyAPIKeyName, "premium-key")
>
> response, err := client.ChatCompletionRequest(schemas.NewBifrostContext(ctx, schemas.NoDeadline), &schemas.BifrostChatRequest{
> Provider: schemas.OpenAI,
> Model: "gpt-4o-mini",
> Input: messages,
> })
>
> ```

## Direct API Key

Context Key: BifrostContextKeyDirectKey
Header: x-bf-direct-key (plus the raw key in Authorization, x-api-key, or x-goog-api-key)
Type: schemas.Key
Required: No

Supply a raw provider API key with the request and have Bifrost use it directly, bypassing the registered key pool entirely. Unlike API Key Selection (which references a *stored* key by ID or name), this passes the secret itself — useful for multi-tenant setups where each caller brings their own provider credentials.

On the gateway, this is double-gated and off by default:

1. The server admin must enable allow_direct_keys (see [client config](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-client.md)).
2. The caller must send x-bf-direct-key: true on the request and the raw provider key in one of Authorization: Bearer <key>, x-api-key, or x-goog-api-key.

Both conditions must hold; neither alone takes effect. Virtual keys (sk-bf-*) in those headers are not treated as direct keys — they continue to resolve as virtual keys.

In the Go SDK there is no flag: set BifrostContextKeyDirectKey to a schemas.Key and it is used as-is.

> [!NOTE]
>
> A direct key is not authentication. If [enforce_auth_on_inference](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-client.md) is enabled, a request with *only* a raw provider key is rejected with 401 — send a virtual key (x-bf-vk) or user token alongside it.
