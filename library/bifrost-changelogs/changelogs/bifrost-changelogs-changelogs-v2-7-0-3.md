---
title: "v2.7.0: 🐞 Fixed (cont. 1)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.7.0.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.7.0: 🐞 Fixed (cont. 1)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-7-0.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-7-0-2.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-7-0-4.md
---

# v2.7.0

> Source: https://docs.getbifrost.ai/changelogs/v2.7.0.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.7.0: 🐞 Fixed (cont. 1).

## 🐞 Fixed (cont. 1)

* Vertex Roleless Items - Responses items with no role (Codex agent_message and function_call) get a role before they are sent to Vertex Gemini
* Vertex Passthrough Body Rewrite - The Vertex passthrough rewrites only the model, cachedContent and operationName fields and no longer alters prompt text
* Vertex Batch Partner Models - Vertex batch creation accepts <publisher>/<id> model names such as meta/llama-3.3-70b-instruct-maas
* Vertex Priority Tier - Priority PayGo is accepted on the us and eu multi-region endpoints as well as global, with an updated model list
* MCP Tools Without a Description - MCP tools with no description no longer fail on Bedrock Converse with an empty description error
* MCP Refresh Token Race - Replicas sharing a config store no longer redeem the same MCP refresh token at the same time, which made upstreams such as Notion revoke the grant
* Failed Stream Spans - A stream that ends on a read error, such as an idle timeout, is traced as failed instead of successful
* OTel Metric Labels - OTel metrics carry the same labels as Prometheus: alias, app, routing_engine_used, routing_rule_id, routing_rule_name and complexity_tier
* Relay Caller Overrides - A caller can no longer replace a relay's extra_headers, switch the method with X-HTTP-Method-Override, or pass its own query credential next to the relay's
* Relay Timeout Errors - A relay timeout names the relay and the timeout that fired. Billed request bodies allow 1000 levels of nesting instead of 64
* Relay Span Dimensions - Relay spans carry the same user, app, team and customer dimensions as LLM spans
* Usage Lost on Config Refresh - A budget or rate-limit charge that lands while a virtual key, team, customer, model config or provider is refreshed is no longer lost, and a refresh cannot move a reset boundary backward
* Usage Baselines - Budget and rate-limit resets and dumps update usage and its persisted baseline together, so already persisted usage is not counted again

## 🐞 Fixed (cont. 2)

* Virtual Key Reload Race - Overlapping reloads of one virtual key are serialized, so a rotated-out key value cannot come back
* Firefox Dashboard Banner - Firefox no longer shows the "Part of the dashboard couldn't load" banner on every page
* Onboarding Checklist - The onboarding checklist no longer loads every virtual key on each dashboard page

## 🗄️ Database Migrations

> [!WARNING]
>
> This release changes the relay_logs table (relay_logs_add_job_debug_widen_job_status): it adds the job_debug column and widens job_status. Bifrost handles concurrent access on the application side, but on large log tables the change still takes locks and adds load. Deploy during a low-traffic window.

* add\_key\_service\_tier\_column - Adds a nullable service_tier column to provider keys. Reversible: drops the column.
* widen\_batch\_jobs\_provider\_status\_and\_endpoint - Widens batch_jobs.provider_status and endpoint to TEXT on Postgres. Non-reversible: narrowing the columns would cut stored relay job statuses and routes.
* add\_mcp\_client\_client\_credentials\_json\_column - Adds the client credentials config column to MCP clients. Reversible: drops the column.
* add\_mcp\_client\_aws\_sigv4\_json\_column - Adds the AWS SigV4 config column to MCP clients. Reversible: drops the column.
* add\_mcp\_oauth\_flow\_origin\_column - Adds an origin column to mcp_oauth_flows. Reversible: drops the column.
* add\_notification\_subject\_resolution\_columns - Adds subject_type, subject_id, resolved_at and resolution to notifications. Reversible: drops the columns.
* add\_notification\_subject\_index - Adds idx_notifications_subject, built concurrently. Reversible: drops the index.
* relay\_logs\_add\_job\_debug\_widen\_job\_status - Adds a nullable job_debug column to relay_logs and widens job_status to TEXT on Postgres. Non-reversible: dropping job_debug or narrowing job_status would lose recorded job details.
