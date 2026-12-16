---
title: "v2.0.0: 🐙 Closed GitHub Issues (cont. 17)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.0.0.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.0.0: 🐙 Closed GitHub Issues (cont. 17)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-0-0.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-0-0-18.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-0-0-20.md
---

# v2.0.0

> Source: https://docs.getbifrost.ai/changelogs/v2.0.0.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.0.0: 🐙 Closed GitHub Issues (cont. 17).

## 🐙 Closed GitHub Issues (cont. 17)

> [!WARNING]
>
> High-throughput deployments: run the logstore migrations during a low-activity window.
>
> Five of the six logstore migrations alter logs, the highest-insert table in Bifrost, and the hourly matview is rebuilt against the full table on the first boot after upgrading. Schedule the upgrade for a low-traffic period, or expect elevated log-write latency while the migrations run.

compat

0.2.0

* fix: force reasoning.effort to "none" in dropUnsupportedParams when a model supports reasoning but not reasoning_with_tool_calls and advertises supports_none_reasoning_effort; models without the flag still have reasoning dropped
* fix: clone json.RawMessage values (such as a raw response_format) in the request copier so the compat clone never shares a backing array with the original request
* feat: add a no-op HTTPTransportPreAuthHook for the new pre-authentication transport phase
* chore: upgraded core to v1.8.0 and framework to v1.6.0

governance

1.7.0

## 🐙 Closed GitHub Issues (cont. 18)

* feat: routing rules and the complexity router are extracted into the dedicated routing plugin: governance now runs at priority 4 and routing at 5, PublishRoutingAllowlist and LoadBalanceProvider are exported on GovernancePlugin and BaseGovernancePlugin and are called from the routing plugin after rule evaluation instead of from governance's PreRequestHook, runPreRequestRouting is removed, and ReloadRoutingRule, RemoveRoutingRule and the routing rule and complexity analyzer handlers leave GovernanceManager and GovernanceHandler for RoutingHandler under /api/routing/* (with deprecated /api/governance/* aliases)
* feat: batch usage reporting: ReportBatchUsage applies settled batch cost, tokens and requests to every budget and rate limit on a BatchUsageReport exactly once per request ID via a claim/release marker with a 7-day TTL, and charges the creating user's tiers when UserID is present; BumpBudgetUsage and BumpRateLimitUsage are added to GovernanceStore; governance IDs, including VK-scoped, user-scoped and global wildcard budgets and rate limits, are collected for batch-create requests that carry no model (thanks [@SahilChoudhary22](https://github.com/SahilChoudhary22)!)
* feat: honor BifrostContextKeySkipModelCheck in EvaluateVirtualKeyRequest so evaluate-only requests such as /inspect bypass the model allowlist while budgets, rate limits and provider checks still apply
* feat: add a no-op HTTPTransportPreAuthHook for the new pre-authentication transport phase
* chore: upgraded core to v1.8.0 and framework to v1.6.0

jsonparser

1.6.0

* feat: add a no-op HTTPTransportPreAuthHook for the new pre-authentication transport phase
* chore: upgraded core to v1.8.0 and framework to v1.6.0

logging

1.7.0
