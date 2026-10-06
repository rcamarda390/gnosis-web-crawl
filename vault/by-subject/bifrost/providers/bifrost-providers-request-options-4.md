---
title: "Request Options: Direct API Key (cont. 1)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/request-options.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Request Options: Direct API Key (cont. 1)."
relates_to: ["bifrost-providers-request-options", "bifrost-providers-request-options-3", "bifrost-providers-request-options-5"]
---

# Request Options

> Source: https://docs.getbifrost.ai/providers/request-options.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Request Options: Direct API Key (cont. 1).

## Direct API Key (cont. 1)

<Tabs>
  <Tab title="Gateway (cURL)">
    ```bash theme={null}
    curl --location 'http://localhost:8080/v1/chat/completions' \
    --header 'x-bf-direct-key: true' \
    --header 'Authorization: Bearer sk-your-real-openai-key' \
    --header 'Content-Type: application/json' \
    --data '{
        "model": "openai/gpt-4o-mini",
        "messages": [{"role": "user", "content": "Hello!"}]
    }'
    ```
  </Tab>

  <Tab title="Go SDK">
    ```go theme={null}
    ctx := schemas.NewBifrostContext(context.Background(), schemas.NoDeadline)
    ctx.SetValue(schemas.BifrostContextKeyDirectKey, schemas.Key{
        ID:     "caller-provided",
        Name:   "caller-provided",
        Value:  schemas.EnvVar{Val: "sk-your-real-openai-key"},
        Models: []string{},
        Weight: 1.0,
    })

    response, err := client.ChatCompletionRequest(ctx, &schemas.BifrostChatRequest{
        Provider: schemas.OpenAI,
        Model:    "gpt-4o-mini",
        Input:    messages,
    })
    ```
  </Tab>
</Tabs>

## Session Stickiness (Session ID)

**Context Key:** `BifrostContextKeySessionID`
**Header:** `x-bf-session-id`
**Type:** `string`
**Required:** No

Keep a session on what served it before, so a conversation keeps hitting the same provider prompt cache. Affinity works at two levels:

* **Provider**: when routing offers more than one provider for what the caller asked for (virtual key weights, load balancing, model catalog candidates), the provider that last served the session is tried first, as long as routing still offers it. Routing decides which providers are allowed; the session only decides their order. A request that names its provider (`openai/gpt-4o`) is never reordered: the caller asked for that provider, so only the key level applies to it, even when a fallback served an earlier turn.
* **Key**: within a provider, the key that last served the session is used while it stays eligible.

Bindings are written when a request is served, never when it fails, and are scoped to the virtual key and user the request is attributed to. A fallback that serves becomes the session's new home. Bindings live in the KV store for the session TTL, refreshed by every served request.

**Retry and Fallback Behavior:**

* **Retries**: A bound key is used for every retry of a request. A session with no key binding yet rotates keys on rate limits like any other request, and the key that serves is the one that gets bound.
* **Fallbacks**: Fallback providers select keys freely. When a fallback serves, the session is rebound to that provider and its key, so the next request starts there.
* **Switch**: `x-bf-session-affinity: off` turns affinity off for a request, at both levels; `on` is the default.
* **Routing trail**: Decisions the session made appear in the request's routing logs under the `session-affinity` engine, which is also listed among the routing engines used. The UI labels it **Session**.
