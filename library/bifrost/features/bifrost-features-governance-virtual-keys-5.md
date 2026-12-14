---
title: "Virtual Keys: Provider access"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/governance/virtual-keys.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Virtual Keys: Provider access."
relates_to:
  - by-subject/bifrost/features/bifrost-features-governance-virtual-keys.md
  - by-subject/bifrost/features/bifrost-features-governance-virtual-keys-4.md
  - by-subject/bifrost/features/bifrost-features-governance-virtual-keys-6.md
---

# Virtual Keys

> Source: https://docs.getbifrost.ai/features/governance/virtual-keys.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Virtual Keys: Provider access.

## Provider access

By default a virtual key is deny-by-default for providers: it can only use providers listed in provider_configs. An empty provider_configs blocks every provider.

Set allow_all_providers to true to grant the key access to every configured provider, including providers added later, without listing each one.

> [tab] Web UI
>
> In the Provider Configurations section of the virtual key form, turn on the Allow all providers toggle. Every configured provider is listed as a row, so you can optionally set per-provider budgets, rate limits, or model/key restrictions on any of them. When the toggle is off, provider access is deny-by-default: only providers listed in provider_configs are allowed, and providers added later are denied.

> [tab] API
>
> ```bash theme={null}
> curl -X POST http://localhost:8080/api/governance/virtual-keys \
>   -H "Content-Type: application/json" \
>   -d '{
>     "name": "All Providers Key",
>     "allow_all_providers": true,
>     "team_id": "team-eng-001",
>     "is_active": true
>   }'
> ```

> [tab] config.json
>
> ```json theme={null}
> {
>   "governance": {
>     "virtual_keys": [
>       {
>         "id": "vk-all",
>         "name": "All Providers Key",
>         "value": "sk-bf-*",
>         "is_active": true,
>         "allow_all_providers": true
>       }
>     ]
>   }
> }
> ```

allow_all_providers coexists with provider_configs. When it is on, a provider that also has a provider_configs entry still has that entry's model allow/blacklist, budgets, rate limits, and key selection applied; providers without an entry get all models, all keys, and no per-provider limits. This lets you allow everything while still capping or restricting specific providers.

#### How access is resolved

Access depends on the allow_all_providers value and whether the provider has a provider_configs entry:

## Provider access (cont. 1)

| Flag value | Listed in provider_configs | Not listed |
| - | - | - |
| false (default) | Allowed, subject to that entry's models, keys, budgets, and rate limits | Denied |
| true | Allowed, subject to that entry's models, keys, budgets, and rate limits | Allowed with all models, all keys, and no per-provider limits |

When allow_all_providers is true:

* A listed provider's allowed_models and blacklisted_models still apply. Allow-all never widens an allowlist: a model outside a listed provider's allowed_models stays denied, and a model in its blacklisted_models stays denied.
* An entry in either list that starts with regex: is an RE2 pattern instead of a name. It must match the whole model name and is case-insensitive, so "allowed_models": ["gpt-4o", "regex:^claude-3-.*"] allows gpt-4o and every claude-3- model, and "blacklisted_models": ["regex:.*-preview$"] blocks every preview. A pattern that is empty, *, or does not compile is refused with 400. Patterns in blacklisted_models win over allowed_models, and patterns are never listed as models.
* A listed provider's budgets, rate limits, and key_ids selection still apply. Allow-all does not lift per-provider limits on providers you have configured.
* Only providers with no provider_configs entry get the open treatment (all models, all keys, no limits).
* Providers added to Bifrost after the key was created are treated as unlisted, so they are allowed automatically without editing the key.

> [!NOTE]
>
> allow_all_providers defaults to false. When it is false, provider access stays deny-by-default via provider_configs.

#### Batches defined by an uploaded file

A batch created from input_file_id or input_blob names its models inside the uploaded input, which Bifrost does not read. When a key restricts models on the provider (an allowed_models list other than *, or any blacklisted_models), such batches are checked against what the provider actually runs:
