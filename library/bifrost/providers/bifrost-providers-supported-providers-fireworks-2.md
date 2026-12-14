---
title: "Fireworks: Disable Store (optional)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/fireworks.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Fireworks: Disable Store (optional)."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-fireworks.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-fireworks-3.md
---

# Fireworks

> Source: https://docs.getbifrost.ai/providers/supported-providers/fireworks.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Fireworks: Disable Store (optional).

## Disable Store (optional)

Fireworks stores Responses API conversations by default (store=true) and keeps them for 30 days, even when your account has zero data retention for other endpoints. Clients on the Anthropic SDK or Chat Completions cannot send store, so enable Disable Store to have Bifrost force store=false on every Fireworks Responses API request, overriding any store value the client sends.

> [tab] Web UI
>
> Open the Fireworks provider, go to the OpenAI Config tab, turn on Disable Store, and click Save Configuration.

> [tab] config.json
>
> ```json theme={null}
> {
>   "providers": {
>     "fireworks": {
>       "keys": [
>         {
>           "name": "fireworks-key-1",
>           "value": "env.FIREWORKS_API_KEY",
>           "models": ["*"],
>           "weight": 1.0
>         }
>       ],
>       "openai_config": {
>         "disable_store": true
>       }
>     }
>   }
> }
> ```

The setting applies to requests sent to Fireworks' OpenAI-compatible /v1/responses endpoint, which is where Bifrost routes /v1/responses traffic and Anthropic SDK traffic that is not using use_anthropic_endpoints. Chat Completions and the Anthropic-compatible /v1/messages endpoint have no store parameter and are unaffected.

## Anthropic-Compatible Endpoints (optional)

Fireworks exposes an Anthropic-compatible Messages endpoint (/v1/messages) alongside its default OpenAI-compatible APIs. Setting use_anthropic_endpoints routes Chat Completions and the Responses API through that endpoint instead. Text Completions and Embeddings are unaffected and always use their OpenAI-compatible endpoints.

Authentication does not change between the two modes: Bifrost sends Authorization: Bearer <key> either way.

The setting can be configured per key, and overridden per model alias:

* Key-level - Sets the default endpoint mode for every request made with that key.
* Alias-level - Overrides the key-level default for a single alias, so one key can serve some aliases through the OpenAI-compatible endpoints and others through the Anthropic-compatible endpoint.

If neither is set, requests fall back to Fireworks' OpenAI-compatible endpoints.

> [tab] Web UI
>
> On the key form, toggle Use Anthropic Endpoints (off by default). To override this for a specific alias, open that alias's expanded row in the deployments table and toggle Use Anthropic endpoints under Fireworks overrides, which takes priority over the key-level setting for that alias only.

> [tab] API
>
> The use_anthropic_endpoints boolean is part of the same key payload used by [Provider Keys Management](https://docs.getbifrost.ai/api-reference/providers/create-a-key-for-a-provider.md), and the alias payload for that key's models entries.
