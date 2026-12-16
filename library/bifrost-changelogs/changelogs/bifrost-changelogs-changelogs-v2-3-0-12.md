---
title: "v2.3.0: ✨ Features (cont. 21)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.3.0.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.3.0: ✨ Features (cont. 21)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-0.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-0-11.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-0-13.md
---

# v2.3.0

> Source: https://docs.getbifrost.ai/changelogs/v2.3.0.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.3.0: ✨ Features (cont. 21).

## ✨ Features (cont. 21)

* Background Jobs Panel - New GET /api/sidekiq/jobs and POST /api/sidekiq/jobs/{id}/cancel list every pending, running or recently finished background job (cost recalculation, Warp log indexing) with progress, and stop one. The notification panel has a Background jobs tab with count badges, Cancel / Stop job and Clear finished. Access uses View and Update on BackgroundJobs
* Exclude Request Types from Object Storage - New logs_store.object_storage_exclude_request_types lists request types (the log object value, for example list_models, embedding, chat_completion_stream) whose logs stay in full in the logs database instead of being offloaded to S3/GCS. Streaming and non-streaming variants are separate types. Logs with hidden content are still cleared from the DB row and not uploaded
* Above-100k Token Pricing Tier - The cost engine now applies the datasheet's *_above_100k_tokens rates (input, output, cache read, 5m and 1h cache write) once a prompt exceeds 100,000 tokens, as Claude Haiku 5.5 bills. Higher tiers (128k, 200k, 272k) still take precedence. The custom pricing override form has the new fields
* Guardrail Detections - Guardrail metadata can now record detect-only policy matches (detections: phase, rule, guardrail, reason and sanitized categories, never the matched text) alongside judge calls. Docs add the A10 Guardrails integration, regex allowed_values, profile execution order, and the prompt guardrails judge model requirements (max_output_tokens default 1000)
* Unified Provider and Model Selectors - Every provider and model picker in the dashboard (provider keys and deployments, CEL builder, routing rules, pricing overrides, model catalog, limits, caching and embedding settings, prompts, model access and the add-provider menu) now uses one ProviderSelector and one ModelSelector, with icons, server-side search and paging, multi-select chips and custom-provider icon fallback. Provider lists in tables collapse into a +N chip

## ✨ Features (cont. 22)

* Entity Picker Infinite Scroll - Virtual key, team, customer, virtual MCP and MCP client pickers load further pages on scroll instead of stopping at the first 20 results, and fetch more when excluded rows leave the list short
* Responsive Toolbars - Virtual Keys, Webhooks and provider card toolbars collapse to icon-only buttons at narrow widths
* Clearer Client Tool Calls in Logs - A Responses log that ends on a client-side tool call labels it as a call (not a result), shows "no arguments" for empty arguments, and links to the next request in the session that carries the tool result
* Sign-In Redirect on MCP Auth Links - When mcp_enable_temp_token_auth is off, visitors opening an OAuth consent or MCP per-user-headers link are sent to /login and back instead of seeing "invalid link". A 401 now carries error.code temp_token_auth_disabled or temp_token_rejected when relevant
* Bifrost CLI - The bifrost CLI covers the published API: api (generated catalog of OpenAPI operations with search and tags), resource commands (models, responses, videos, providers, ...), chat, infer, request/http, context, auth, usage, keys, configure/unconfigure (reversible native-agent setup with receipts and rollback) and completion. It authenticates to the gateway (SSO in the interactive launcher and authenticated harness launches, with its own browser auth identity). Output is --output table|json|yaml|raw, and destructive operations require --yes
