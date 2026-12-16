---
title: "v2.3.0: ✨ Features (cont. 23)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.3.0.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.3.0: ✨ Features (cont. 23)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-0.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-0-12.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-0-14.md
---

# v2.3.0

> Source: https://docs.getbifrost.ai/changelogs/v2.3.0.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.3.0: ✨ Features (cont. 23).

## ✨ Features (cont. 23)

* Helm Chart 2.1.44 - The chart can now set the config fields added since 2.1.43, including proxy_config, entity access_profile, the business-unit-data/customer-data scopes, routing ttft_timeout_ms, storage.configStore/storage.logsStore statementTimeout and idleInTransactionSessionTimeout, bifrost.client.compat.forceReasoningOnlyModelsToResponses, bifrost.client.deleteExpiredVirtualKeys, bifrost.client.oauth2ServerConfig.allowedRedirectUris, virtual key delete_after_expire/disable_content_logging/business_unit_id, bifrost.mcp.clientConfigs[].requirePublicTarget, semantic cache cache_tool_call_responses, object-form routing rule fallbacks, bifrost.governance.complexityAnalyzerConfig.jev.criteria and bifrost.mcp.toolManagerConfig.maxInstructionsPerClient/maxInstructionsTotal. New topologySpreadConstraints spreads replicas across nodes and zones, and extraContainers adds sidecars (native sidecars go in initContainers with restartPolicy: Always, refused on Kubernetes older than 1.29)

## ⚙️ Upgrade Notes

These entries change a default, a status code, a response shape or a Go SDK type. The matching entries above describe each change in full.

## ⚙️ Upgrade Notes (cont. 1)

* Agent Gateway (A2A) - optional; set client.a2a_external_client_url for push and stable card URLs, and server.a2a_grpc_base_domain + server.a2a_grpc_port (plus wildcard DNS) for gRPC. Custom schemas.Tracer implementations must add ReleaseTrace.
* Warp AI Assistant (alpha) - on by default in OSS; set feature_flags.flags.warp.enabled: false to keep it hidden.
* Cloudflare Workers AI Provider - the name cloudflare is reserved; migrate a custom provider named cloudflare with the dashboard dialog or recreate it with cloudflare_key_config.account_id.
* Decisions API in OpenAI Shape - map-form /v1/decisions bodies are deprecated (still served); update Go SDK code to the new BifrostDecisionRequest fields.
* Decision Emulation Is Opt-In - decisions on non-decision models return unsupported_operation; set compat.convert_decision_to_responses: true or send x-bf-compat: ["convert_decision_to_responses"] to keep emulation.
* Multimodal Embeddings - Go SDK BifrostEmbeddingRequest.Input is now []EmbeddingInputItem; HTTP bodies are unchanged.
* xAI Realtime - refusal and content-filter stops are logged as model_refusal errors; exclude that error type from error-rate alerts if needed.
* Web Search Priced per Request - rename search_context_cost_per_query to web_search_cost_per_request in config.json overrides; read counts from usage.tool_usage.web_search.num_requests.
* Compat: Route Reasoning-Only Models to Responses - turned on for existing deployments; set compat.force_reasoning_only_models_to_responses: false to keep the old behavior.
* Chat reasoning.mode and reasoning.summary - the /openai chat route strips reasoning.summary; send it through extra_params there.
* Failure Classification and Smarter Key Rotation - a model missing on every key returns the provider's 404 instead of 502 upstream_credentials_exhausted; update alerts on that error and on fail_reason values.
