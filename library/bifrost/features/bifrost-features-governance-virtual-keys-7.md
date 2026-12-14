---
title: "Virtual Keys: Relay access (cont. 2)"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/governance/virtual-keys.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Virtual Keys: Relay access (cont. 2)."
relates_to:
  - by-subject/bifrost/features/bifrost-features-governance-virtual-keys.md
  - by-subject/bifrost/features/bifrost-features-governance-virtual-keys-6.md
  - by-subject/bifrost/features/bifrost-features-governance-virtual-keys-8.md
---

# Virtual Keys

> Source: https://docs.getbifrost.ai/features/governance/virtual-keys.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Virtual Keys: Relay access (cont. 2).

## Relay access (cont. 2)

> [tab] config.json
>
> ```json theme={null}
> {
>   "governance": {
>     "virtual_keys": [
>       {
>         "id": "vk-research",
>         "name": "research-assistant",
>         "value": "env.RESEARCH_VK",
>         "relay_configs": [
>           { "relay_name": "web-search", "routes": ["*"] },
>           { "relay_name": "translate", "routes": ["6f1c2a9e-3b4d-4e5f-8a7b-9c0d1e2f3a4b"] }
>         ]
>       }
>     ]
>   }
> }
> ```
>
> Relays in the same file are loaded before virtual keys, so a key can be granted a relay declared next to it. To name a route in the file, pin its id on the relay's route (see [Routes](by-subject/bifrost/relays/bifrost-relays-routes.md)). A grant that names an unknown relay is skipped with a warning; the rest of the key is loaded.
>
> When the key's entry is synced from the file, relay_configs is its whole list: leaving it out or setting [] leaves the key with no relays, and grants made in the dashboard are replaced. An entry is synced when it changes, and on every start when config.json is the [source of truth](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-source-of-truth.md).

> [tab] Helm
>
> ```yaml theme={null}
> bifrost:
>   governance:
>     virtualKeys:
>       - id: vk-research
>         name: research-assistant
>         value: "env.RESEARCH_VK"
>         relay_configs:
>           - relay_name: web-search
>             routes: ["*"]
>           - relay_name: translate
>             routes: ["6f1c2a9e-3b4d-4e5f-8a7b-9c0d1e2f3a4b"]
>
> # Load RESEARCH_VK into the pod from a Kubernetes Secret.
> # The value must start with sk-bf-, for example sk-bf-$(openssl rand -hex 24).
> envFrom:
>   - secretRef:
>       name: research-virtual-key
> ```
>
> relay_configs follows the same sync rules as config.json.

## Relay access (cont. 3)

> [!NOTE]
>
> relay_grants is deprecated but still works everywhere relay_configs does: "relay_grants": [{ "relay_name": "web-search" }] grants the whole relay, the same as relay_configs with routes: ["*"]. When a request or file entry has both, relay_configs is used and relay_grants is ignored. Responses still include relay_grants, listing only the relays the key may call on every route. Moving a config.json key from relay_grants to relay_configs with ["*"] changes nothing, so the key is not synced again.

The key is sent on relay calls the same way as on model calls (x-bf-vk, Authorization: Bearer sk-bf-... and so on). Bifrost reads it and never forwards it; the relay signs in to the API with its [own credential](by-subject/bifrost/relays/bifrost-relays-configuration.md). See [Relay a POST request](https://docs.getbifrost.ai/api-reference/relays/relay-a-post-request.md) in the API reference.

A key without access is refused before the API is called, with 403 and the type relay_blocked (see Error Responses).

What applies to a relay call. A relay has no provider or model, so only the key-wide rules apply:

| Applies | Does not apply |
| - | - |
| The key, team and customer budgets (and business unit, access profile and project budgets in Enterprise — a project with accounting_mode: project_only is the one exception: the project's budget alone is charged, and the caller's own budgets are skipped) | Provider access, model budgets and model rate limits |
| The key's request rate limit | Token rate limits (a relay call has no tokens to count) |
| Key status and expiry | Model restrictions, even when the relay [records a model](by-subject/bifrost/relays/bifrost-relays-pricing.md) |
| [Required headers](by-subject/bifrost/features/bifrost-features-governance-required-headers.md) | Routing rules and fallbacks |
