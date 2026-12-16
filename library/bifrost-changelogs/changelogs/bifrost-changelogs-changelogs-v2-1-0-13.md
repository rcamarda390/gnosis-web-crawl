---
title: "v2.1.0: ✨ Features (cont. 2)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.1.0.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.1.0: ✨ Features (cont. 2)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-1-0.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-1-0-12.md
---

# v2.1.0

> Source: https://docs.getbifrost.ai/changelogs/v2.1.0.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.1.0: ✨ Features (cont. 2).

## ✨ Features (cont. 2)

* feat: route Azure DeepSeek Responses requests from coding harnesses to chat completions, fall back for models without a Responses endpoint, and gate it on the compat.azure_deepseek toggle
* feat: log every dropped parameter and request-type conversion as a structured per-request entry
* feat: persist the served model from the provider response

governance

1.7.1

* feat: add the project dimension to governance context and permit evaluation, refusing requests that name a project outside their scope
* feat: resolve every request onto a single grant so limit assembly, enforcement and billing use one resolved access, and replace the per-VK MCP server map with MCPGatewayAdmitter admission
* feat: add virtual MCP support with VK assignments, slug endpoints and the explicit tool whitelisting convention, and stop serving disabled MCP clients
* feat: add allow_all_providers on virtual keys
* feat: add ScopedModelLimits, ProviderScopedModelLimitsInScope and the split GlobalProviderLimits/PermitModelLimits primitives so provider-scoped budgets take part in load-balancing candidate exclusion
* feat: rename AllowOnAllVirtualKeys to AllowByDefault with backward-compatible aliases
* feat: honour the rotation grace-period previous value in virtual key auth
* feat: require auth for realtime connections when enforced on inference
* feat: replace user-scoped model configs with ExtraScopedIDsResolver
* feat: add semantic complexity routing hooks and cachemetadata renames
* feat: add a focused usage snapshot for cheaper accounting reads
* fix: apply rate limits on model-less passthrough requests
* fix: honour allowed_models: ["*"] when the synced catalog is empty
* fix: update job accounting for the provider job table

jsonparser

1.6.1

* chore: upgraded core to v1.8.5 and framework to v1.6.1

logging

1.7.1

## ✨ Features (cont. 3)

* feat: record tool_call_names and populate tool_calls on log entries
* feat: persist the served model from the provider response
* feat: add project, complexity routing and session ID columns to log entries
* feat: add log-level filtering to plugin and routing decision logs
* feat: record video job costs and debug data in job accounting
* feat: wire tracing into async jobs and split converter processing into span buckets
* feat: rename cache and routing debug payloads to metadata

maxim

1.7.1

* chore: upgraded core to v1.8.5 and framework to v1.6.1

mocker

1.6.1

* chore: upgraded core to v1.8.5 and framework to v1.6.1

modelcatalogresolver

1.1.1

* chore: upgraded core to v1.8.5 and framework to v1.6.1

otel

1.5.1

* feat: add project_id and project_name span attributes and metric labels
* feat: add the export_overhead_spans toggle to filter internal overhead spans
* feat: rename cache and routing debug attributes to metadata

prompts

1.1.1

* chore: upgraded core to v1.8.5 and framework to v1.6.1

routing

1.0.1

* feat: replace the keyword complexity scorer with a semantic classifier over three tiers and curated exemplars, add vector stores with the chromem backend, harness-aware input extraction, LLM classifier fallback, session-aware routing, cross-node warm coordination with generation reclamation, and a 750-phrase combined limit; tier_boundaries is deprecated and ignored
* feat: evaluate routing rules from a GovernanceScope read off the resolved access grant

semanticcache

1.6.1

* fix: handle hex value fields and remove the score filter in the Redis store
* feat: share vector store warm coordination and chromem cleanup with the complexity router
* feat: rename cache debug payloads to cache metadata

telemetry

1.6.1

* feat: add project_id and project_name metric labels
* feat: add routing embedding and LLM classifier request and cost counters
* feat: rename cache and routing debug attributes to metadata
