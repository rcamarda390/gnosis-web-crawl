---
title: "v2.7.0: 🐙 Closed GitHub Issues (cont. 2)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.7.0.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.7.0: 🐙 Closed GitHub Issues (cont. 2)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-7-0.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-7-0-4.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-7-0-6.md
---

# v2.7.0

> Source: https://docs.getbifrost.ai/changelogs/v2.7.0.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.7.0: 🐙 Closed GitHub Issues (cont. 2).

## 🐙 Closed GitHub Issues (cont. 2)

* fix: tools with a root-level oneOf, anyOf or allOf keep their parameters through MCP discovery, and each provider gets the union or one merged object depending on the model (supports_root_schema_composition)
* fix: Bedrock InvokeModel forwards Anthropic document blocks, including URL sources, and returns a 4xx for input it cannot forward
* fix: Bedrock invoke and Converse routes carry every member of a tool result, including images and documents
* fix: a Bedrock Converse response cut off at max_tokens mid-reasoning returns the reasoning block instead of an empty message
* fix: signed reasoning from Grok models on Bedrock is replayed on later turns
* fix: reasoning_details are replayed on assistant messages sent to OpenRouter
* fix: OpenRouter Responses requests send prompt_cache_options only with mode explicit
* fix: signed Anthropic thinking blocks with empty text are kept on multi-turn requests
* fix: the strip-and-retry for a refused foreign redacted_thinking block runs on raw-body Anthropic messages requests from Claude Code
* fix: an Anthropic advisor tool's model is resolved through the key's aliases
* fix: summary is serialized only on reasoning Responses items, so replayed function_call items with encrypted_content are accepted by OpenAI
* fix: OpenAI and Azure image edits accept input images referenced by URL
* fix: roleless Responses items get a role before they are sent to Vertex Gemini
* fix: the Vertex passthrough rewrites only the model, cachedContent and operationName fields and no longer alters prompt text
* fix: Vertex batch creation accepts <publisher>/<id> model names
* fix: Vertex Priority PayGo is accepted on the us and eu multi-region endpoints as well as global, with an updated model list
* fix: MCP tools with no description keep a nil description, so Bedrock Converse no longer rejects them
* fix: a stream that ends on a read error completes its span as failed

## 🐙 Closed GitHub Issues (cont. 3)

* fix: a caller can no longer replace a relay's extra_headers, switch the method with X-HTTP-Method-Override, or pass its own query credential next to the relay's
* fix: a relay timeout names the relay and the timeout that fired, and billed request bodies allow 1000 levels of nesting instead of 64
* fix: relay spans carry the same SpanEnrichment as LLM spans

Framework

1.14.0

* feat: service_tier column on provider keys and key aliases (migration add_key_service_tier_column)
* feat: storage and token minting for the MCP client_credentials auth type (migration add_mcp_client_client_credentials_json_column)
* feat: storage for the MCP aws_sigv4 auth type (migration add_mcp_client_aws_sigv4_json_column)
* feat: oauth2_server_config.browser_base_url and additional_issuer_urls for MCP OAuth on several hostnames
* feat: per-user MCP OAuth flows record the page the sign-in started from (migration add_mcp_oauth_flow_origin_column)
* feat: relay async jobs settle on the shared job accounting engine, with a relay settler, a Relay Logs recorder and a per-job poll schedule (migration widen_batch_jobs_provider_status_and_endpoint)
* feat: Relay Logs store job_debug for each job row, with an unpriced filter and search on job id (migration relay_logs_add_job_debug_widen_job_status)
  > [!WARNING]
  >
  > widen_batch_jobs_provider_status_and_endpoint and relay_logs_add_job_debug_widen_job_status cannot be rolled back: narrowing the columns or dropping job_debug would lose stored relay job details.
* feat: notifications can carry a subject and be resolved once it is handled (migrations add_notification_subject_resolution_columns and add_notification_subject_index)
* fix: replicas sharing a config store take a per-token lock before redeeming an MCP refresh token
* fix: Responses retrieve, retrieve-stream and cancel requests are priced at zero, so a Gemini interaction run is billed once

compat

0.5.8

* chore: upgraded core to v1.17.0 and framework to v1.14.0

governance

1.12.4
