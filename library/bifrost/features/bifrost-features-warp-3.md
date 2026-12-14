---
title: "Warp: Configure Warp (cont. 2)"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/warp.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Warp: Configure Warp (cont. 2)."
relates_to:
  - by-subject/bifrost/features/bifrost-features-warp.md
  - by-subject/bifrost/features/bifrost-features-warp-2.md
  - by-subject/bifrost/features/bifrost-features-warp-4.md
---

# Warp

> Source: https://docs.getbifrost.ai/features/warp.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Warp: Configure Warp (cont. 2).

## Configure Warp (cont. 2)

> [tab] config.json
>
> ```json theme={null}
> {
>   "feature_flags": {
>     "flags": {
>       "warp": { "enabled": true }
>     }
>   },
>   "warp": {
>     "enabled": true,
>     "provider": "anthropic",
>     "model": "claude-sonnet-5-5",
>     "api_key_id": "a1b2c3d4-warp-key",
>     "additional_models": [
>       { "provider": "openai", "model": "gpt-4o" }
>     ],
>     "max_iterations": 8,
>     "request_timeout_seconds": 120,
>     "history_retention_days": 30,
>     "system_prompt_suffix": "Our production virtual keys are prefixed with prod-.",
>     "embedding_provider": "openai",
>     "embedding_model": "text-embedding-3-small",
>     "embedding_dimension": 1536,
>     "log_vector_store_namespace": "BifrostWarpLogs",
>     "semantic_search_threshold": 0.5,
>     "semantic_search_limit": 10,
>     "topic_discovery_min_requests": 100
>   }
> }
> ```
>
> The warp section takes the same fields as the API, and Bifrost saves it at startup exactly as if it came from the settings page. It is validated the same way, and the log embedding namespace is created the same way. A section the settings page would refuse is logged as a warning and not applied. The stored settings stay as they were.
>
> How the file and the dashboard share these settings depends on [source_of_truth](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-source-of-truth.md):
>
> * split (default): the section is applied when it is new or has changed since the last startup. Edits made in the dashboard are kept until you change the section.
> * config.json: the section is applied on every startup, so dashboard edits last only until the next restart.
>
> Omit the section to manage Warp entirely from the dashboard. The warp feature flag is set separately. The section is saved whether or not the flag is on, but Warp stays hidden until the flag is on.

## Settings reference

| Field | UI label | Default | Rules | Description |
| - | - | - | - | - |
| enabled | Enable Warp | false | Requires a connected vector store | Shows Warp in the dashboard. |
| provider, model | Default model | - | Required when enabled. Must be a known provider. | The model that runs Warp's agent loop. |
| api_key_id | API key | Any key | ID of one of the provider's configured keys | Pins Warp to one key. Leave it empty to load-balance, or for a provider that needs no key. Warp stores a reference to the key, never the secret itself. |
| virtual_key_id | Virtual key | None | ID of an existing, active virtual key. Checked when the value changes. | The key Warp's model calls present when the person asking has no user identity. See Warp's virtual key. Omitted keeps the stored value; "" clears it. |
| additional_models | Model N | [] | Up to 20, each with provider and model, no duplicates | Extra models people can switch to in the chat panel. Each entry takes an optional api_key_id. |
| max_iterations | Max iterations | 8 | 0 (default) or 2–20 | How many tool-call rounds Warp may run before it must answer. The last round is reserved for answering, so 1 is rejected. |
| request_timeout_seconds | Request timeout (seconds) | 120 | Not negative | Deadline for each call to Warp's model. Raise it for slow self-hosted models. |
| history_retention_days | Chat history retention (days) | 30 | Not negative. 0 means the default. | How long a saved chat is kept after its last turn. Independent of log retention. |
| system_prompt_suffix | Additional instructions | - | - | Text appended to Warp's built-in prompt, such as your naming conventions or cost model. It cannot replace the built-in instructions. |
| temperature | Temperature | Provider default | 0–2 | Sampling temperature. Omit it to use the provider's default. 0 is valid and fully deterministic. |
