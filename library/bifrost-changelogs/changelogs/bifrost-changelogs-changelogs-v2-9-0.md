---
title: "v2.9.0"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.9.0.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.9.0."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-9-0-2.md
---

# v2.9.0

> Source: https://docs.getbifrost.ai/changelogs/v2.9.0.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.9.0.

> v2.9.0 changelog - 2026-12-08

> [tab] NPX
>
> ```bash theme={null}
> npx -y @maximhq/bifrost --transport-version v2.9.0
> ```

> [tab] Docker
>
> ```bash theme={null}
> docker pull maximhq/bifrost:v2.9.0
> docker run -p 8080:8080 maximhq/bifrost:v2.9.0
> ```

Bifrost(HTTP)

2.9.0

## ✨ Features

* Gateway Safeguard Review - The Anthropic Messages safeguards field (dangerous_tool_use) now works on every provider. On a provider or model without native support, Bifrost removes the field from the upstream call. It then reviews each returned tool call with a two-stage classifier: a severity score, followed by a reasoning pass for scores of 50 or more. It returns safeguard_results in the native shape for unary, streaming and async requests. Set the classifier models globally in Client Settings, per provider, or per request with the x-bf-safeguard-stage1-classifier, x-bf-safeguard-stage2-classifier and x-bf-safeguard-classifier headers. Classifier calls show up in logs nested under the request they reviewed. The new safeguard_classifier_only log filter isolates them. The semantic cache and routing rules skip them.
* Per-Route Relay Access - Relay routes now have stable IDs that survive edits, reorders and config.json reloads. Virtual keys can be granted specific routes of a relay through the new relay_configs field, for example /search but not /extract. ["*"] grants every route.
  > [!NOTE]
  >
  > relay_grants is still accepted over HTTP and in config.json, and it means every route. Go SDK callers of Access.IsRelayAllowed, Access.DeniedPermitsForRelay, Permit.RelayPermits, ConfigStore.ReplaceVirtualKeyRelayGrants and grant.WithRelayPermits must move to the new route-aware signatures. Custom ConfigStore implementations must add GetRelayRouteIDs and RegisterRelayGrantTable.
* Multi-Region Object Storage Peers - Several nodes can share one logs database while each writes payloads to its own bucket. Give each object store an id. List the other nodes' buckets under object_storage_peers. Each log row records object_store_id, and a node reads or deletes the payload from the store that holds it.

## ✨ Features (cont. 1)

* Object Storage Routes - New object_storage_routes in the logs_store config. A route copies the logs that match its criteria, such as guardrail outcomes or status codes, to its own bucket. Copies are asynchronous and never slow down log writes. Request types excluded from offload are copied too. Each route reports how many copies it wrote and dropped.
* Configurable Object Storage Tags - The object tags on stored log objects are now configurable per log table (logs, mcp_logs, agent_logs, relay_logs) in Logging settings. Each tag reads a field from the log row or carries a static value, which can be a literal or an env.VAR reference.
* Errors-Only Raw Request/Response Capture - New per-provider raw_request_response_mode. The default, all, keeps today's behavior. errors_only applies send_back_raw_request, send_back_raw_response and store_raw_request_response only to provider attempts that failed. This keeps raw payloads for debugging without the storage cost on every successful request.
* Fireworks Rune Decisions - Decision requests for Fireworks' Rune model go to the native POST /v1/systemone endpoint.
* Bedrock Inference Profiles in List Models - Bedrock list models now also calls ListInferenceProfiles. Cross-region profile IDs (us., eu., apac., global.) appear in /v1/models next to the bare model IDs.
* Anthropic Model Descriptions - /anthropic/v1/models returns a description for each model and a cleaner display_name, both taken from the model catalog, so Claude Code's /model picker shows them. Rows that share an ID after the provider prefix is removed are merged.
* Vertex Gemini Streamed Tool Arguments - On Vertex, Gemini 3 and newer models now stream function call arguments piece by piece instead of in one chunk at the end. Set eager_input_streaming: false on every function tool to opt out.

## ✨ Features (cont. 2)

* OTel Custom Labels - OpenTelemetry profiles accept custom_labels, so pushed metrics can carry user-defined dimensions such as an application ID or environment. Requires metrics_enabled.
