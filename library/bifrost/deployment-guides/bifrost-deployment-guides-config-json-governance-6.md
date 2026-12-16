---
title: "Governance: Project Fields"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/config-json/governance.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Governance: Project Fields."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-governance.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-governance-5.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-governance-7.md
---

# Governance

> Source: https://docs.getbifrost.ai/deployment-guides/config-json/governance.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Governance: Project Fields.

## Project Fields

| Field | Required | Description |
| - | - | - |
| name | Yes | Unique project name. Declarations are matched to stored projects by name |
| description | No | Free-form description |
| is_active | No | Defaults to true |
| expires_at | No | RFC 3339 timestamp after which the project allows nothing |
| access_rule | Yes | union leaves the caller's own access untouched (a project with no provider or MCP config then only accounts for spend); intersect permits only what both the caller and the project allow |
| membership_mode | No | explicit (default) consults the membership rows; open lets any caller opt in. An open project cannot use split_policy: equal |
| accounting_mode | No | Which ledgers spend lands on: both (default), project_only, or principal_only |
| split_policy | No | none (default) shares every cap the project holds; equal gives every member an equal slice of every budget and rate limit at every tier: the project's own, each provider's, and each model's |
| calendar_aligned | No | Snap reset windows to calendar boundaries instead of rolling from first use |
| disable_content_logging | No | Tri-state. Omit to inherit the request's virtual key setting, or client.disable_content_logging when the key has none. true keeps the project's request and response content out of the log store (unless an allowed x-bf-disable-content-logging: false header re-enables it for one request) and out of observability connector export. false stores content for the project even when the key or client setting turns it off. Either value overrides the virtual key's. See [Content Logging](by-subject/bifrost/features/bifrost-features-observability-content-logging.md) |
| budgets | No | Project-level spend caps, each with max_limit and reset_duration |
| rate_limit | No | Request and token limits: request_max_limit, request_reset_duration, token_max_limit, token_reset_duration |
| provider_configs | No | One entry per provider, see below |

## Project Fields (cont. 1)

| Field | Required | Description |
| - | - | - |
| mcp_configs | No | One entry per MCP client: mcp_client_name (as declared under mcp.client_configs) and tools_to_execute (["*"] allows every tool; empty or omitted allows none, regardless of the top-level version) |
| virtual_mcps | No | Virtual MCPs assigned to the project, one virtual_mcp_name per entry, resolved on startup. A scoped request can reach each at its /mcp/<slug> endpoint. virtual_mcp_id is accepted as an alternative and wins when both are set |

Budgets and rate limits inside a project are declared without ids.

## Project Provider Config Fields

| Field | Required | Description |
| - | - | - |
| provider_name | Yes | Provider this entry allows. A project names each provider at most once |
| all_models_allowed | No | Allow every model of the provider |
| allowed_models | No | Allowed model names, ignored when all_models_allowed is true; "regex:<pattern>" entries are RE2 patterns matched case-insensitively against the whole model name |
| blacklisted_models | No | Models blocked even if allowed; ["*"] blocks all; "regex:<pattern>" entries are RE2 patterns matched case-insensitively against the whole model name |
| key_ids | No | Keys that may serve the request; ["*"] allows all, empty or omitted allows none, regardless of the top-level version. Each id must belong to this provider |
| weight | No | Load-balancer seed weight; omit to leave the caller's own preference standing |
| budgets | No | Spend caps on this provider inside the project |
| rate_limit | No | Request and token limits on this provider inside the project |
| model_budgets | No | Per-model caps under this provider: model_name, budgets, and an optional rate_limit. The * tier is not accepted here |
