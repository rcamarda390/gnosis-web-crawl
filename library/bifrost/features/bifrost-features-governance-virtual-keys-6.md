---
title: "Virtual Keys: Provider access (cont. 2)"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/governance/virtual-keys.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Virtual Keys: Provider access (cont. 2)."
relates_to:
  - by-subject/bifrost/features/bifrost-features-governance-virtual-keys.md
  - by-subject/bifrost/features/bifrost-features-governance-virtual-keys-5.md
  - by-subject/bifrost/features/bifrost-features-governance-virtual-keys-7.md
---

# Virtual Keys

> Source: https://docs.getbifrost.ai/features/governance/virtual-keys.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Virtual Keys: Provider access (cont. 2).

## Provider access (cont. 2)

* OpenAI and Azure run the models named in each input row and ignore the model on the batch request, so creating a file- or blob-based batch requires a key that allows every model of that provider. Otherwise the request is refused with 403 (model_blocked), even if an allowed model is supplied.
* Gemini, Vertex, and Bedrock run the model named on the batch request, so that model must be supplied and allowed by the key.

A custom provider is held to the rule of its base provider type, since it runs that provider's batch API. A request that names a file or blob and inline requests together is refused with 400: no provider runs inline requests beside a file, so the batch's work must be named once.

Inline batches (requests) are checked per item and are unaffected, as are keys that allow every model of the provider.

#### Passthrough requests

A passthrough route forwards the request body as the provider reads it. When a key restricts models on the provider, every model the body names is checked: the model of a JSON object body, or the model of each task in a task array (Runware). A passthrough request that names no model anywhere, neither in its path nor in its body, is refused with 403 (model_blocked) under such a key, since the provider would still run a model the key never allowed. Keys that allow every model of the provider forward every passthrough body as before.

## Relay access

A virtual key can call a [relay](by-subject/bifrost/relays/bifrost-relays-overview.md) only after you grant it that relay. A new key has no relay access, and each relay is granted separately, on all of its [routes](by-subject/bifrost/relays/bifrost-relays-routes.md) or only some. Relay access is separate from provider, MCP and agent access: a key that may call the web-search relay gains nothing on /v1/chat/completions, and the other way round.

## Relay access (cont. 1)

> [tab] Web UI
>
> 1. Open Virtual Keys and create or edit a key.
> 2. Find Relay access.
> 3. Pick each relay the key may call from Select a relay to add. Each granted relay appears as a row with its address (/relay/<name>), which you can remove again.
> 4. In the row's route picker, keep All routes or pick only the routes the key may call. Picking a route clears All routes, and picking All routes clears the routes.
> 5. Save the key.
>
> The key's details show the granted relays and their routes under Relay access, or No relays granted.
>
> To grant relay access over the API, send relay_configs with [Create virtual key](https://docs.getbifrost.ai/api-reference/governance/create-virtual-key.md) or [Update virtual key](https://docs.getbifrost.ai/api-reference/governance/update-virtual-key.md):
>
> ```json theme={null}
> {
>   "relay_configs": [
>     { "relay_name": "web-search", "routes": ["*"] },
>     { "relay_name": "translate", "routes": ["6f1c2a9e-3b4d-4e5f-8a7b-9c0d1e2f3a4b"] }
>   ]
> }
> ```
>
> routes works like allowed_models on a provider config:
>
> | routes | The key may call |
> | - | - |
> | ["*"] | every route of the relay, including calls no route matches when the relay has skip_route_check on |
> | route IDs | only those routes; a call that matches no route is refused |
> | omitted or [] | none of the relay |
>
> Route IDs are the id of each entry in the relay's routes, returned by [Get relay](https://docs.getbifrost.ai/api-reference/relays/get-relay.md). On update, relay_configs replaces the key's list: leave it out to keep the current access, or send [] to remove it all. A name that matches no relay, a route ID that is not one of the relay's routes, or the same relay listed twice is refused with 400.
