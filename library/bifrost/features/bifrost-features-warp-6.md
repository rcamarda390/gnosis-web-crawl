---
title: "Warp: What Warp can look up"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/warp.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Warp: What Warp can look up."
relates_to:
  - by-subject/bifrost/features/bifrost-features-warp.md
  - by-subject/bifrost/features/bifrost-features-warp-5.md
  - by-subject/bifrost/features/bifrost-features-warp-7.md
---

# Warp

> Source: https://docs.getbifrost.ai/features/warp.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Warp: What Warp can look up.

## What Warp can look up

Warp uses only these read-only tools:

| Tool | What it does |
| - | - |
| query_logs | Lists matching log rows: provider, model, status, latency, tokens, cost, virtual key, user, and error. |
| count_logs | Counts and summarizes matching requests without fetching rows. |
| get_log_detail | Fetches one log with a longer preview of its content. |
| get_request_trace | Shows one request's path: retries, fallbacks, guardrail and cache decisions, and a latency breakdown. |
| query_metrics | Totals and time series for requests, cost, tokens, latency percentiles, and throughput. |
| query_usage_by | Ranks a dimension (provider, model, user, virtual key, team, and so on) by cost, requests, or tokens, with the trend against the previous period. |
| query_model_performance | Ranks models by usage and spend, and compares latency and throughput across providers. |
| semantic_search_logs | Finds conversations by meaning. Available only when the log index is set up. |
| render_chart | Draws a line or bar chart from a query run on the server. Up to 6 charts per answer. |
| describe_filter_space | Lists who is asking, which teams, customers, and business units they could mean, and real values for each filter. |
| describe_virtual_key | Shows a virtual key's budget, rate limit, and allowed providers and models. |
| describe_user_limits | Shows a person's budgets and rate limits with current usage. Enterprise only. |
| ask_user | Asks you a multiple-choice question. |

Warp has no tool that changes configuration, sends requests to providers on your behalf, or reads data outside the logs store and governance settings.

## Access and scoping

### Who can use Warp

Without authentication, anyone who can open the dashboard can use Warp. With [RBAC](by-subject/bifrost/enterprise/bifrost-enterprise-rbac.md) (Enterprise), access is split across two resources:

| Resource | Permission | Grants |
| - | - | - |
| Warp | View | See the Warp settings page. Also required to use the chat panel. |
| Warp | Update | Change Warp's settings, including which models it offers, and run backfills. |
| WarpSession | View | Use the chat panel and see your own conversation history. |
| WarpSession | Delete | Delete your own conversations. |

Saving the configuration and running a backfill require an administrator: the local admin, or (with RBAC) a role with Update on Warp. Other callers get 403. When dashboard authentication is turned off, every caller counts as the local admin.

### What data Warp reads

Every tool call runs as the person asking. With Enterprise row-level access control, Warp sees exactly the logs that person could see on the Logs page, and semantic search results are filtered the same way.

When a question does not say whose traffic it means, Warp chooses a default:

* A signed-in user with restricted access - their own traffic.
* An unrestricted caller, such as an administrator - the whole deployment.
* No user identity, and several teams, customers, or business units to choose from - Warp asks which one you mean.

Naming a scope in the question ("for the payments team") always overrides the default.

## Cost and governance

Warp's model calls go through the full Bifrost pipeline, so they appear on the Logs page with the app name Warp and the user agent bifrost-warp/1. Calls from one conversation share a session ID equal to the conversation ID. MCP tools are never attached to Warp's calls.

Warp's traffic is subject to the same governance as any other request. If a budget, rate limit, or model restriction applies to the person asking, Warp reports that its model call was refused and why (budget_exceeded, rate_limited, or model_blocked).
