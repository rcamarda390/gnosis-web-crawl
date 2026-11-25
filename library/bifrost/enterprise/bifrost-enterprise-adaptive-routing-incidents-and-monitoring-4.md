---
title: "Incidents and Monitoring: In the request logs"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/adaptive-routing/incidents-and-monitoring.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Incidents and Monitoring: In the request logs."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-adaptive-routing-incidents-and-monitoring.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-adaptive-routing-incidents-and-monitoring-3.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-adaptive-routing-incidents-and-monitoring-5.md
---

# Incidents and Monitoring

> Source: https://docs.getbifrost.ai/enterprise/adaptive-routing/incidents-and-monitoring.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Incidents and Monitoring: In the request logs.

## In the request logs

What adaptive routing decided for a request is written to its log, whether or not history is recorded. Open a request in Logs and its Routing tab starts with the Adaptive Routing card.

The Adaptive Routing card in a request's Routing tab: a request that named a failing OpenAI was redirected to Azure, with OpenAI passed over as failed and a rate limited key skipped

| Row | What it shows |
| - | - |
| Decision | How the provider was decided, and for a redirected request where it was moved from and to. |
| Fallback | Whether this attempt ran on a fallback adaptive routing added. |
| Provider | The provider's state, and the providers passed over with their states. |
| Key | The key picked for this attempt, its state and how it was picked, and the keys skipped with why. |
| Failed as | How the attempt failed, when it did. |

View in routing history opens the dashboard on the hour around the request, filtered to its provider.

The Logs filters have an Adaptive Routing group to find requests by these decisions, for example every request redirected away from the provider it named, or every attempt that was the check of a held key.

The LLM Logs page with the Adaptive Routing filter group open in the Filters panel, listing provider decisions such as Chosen by adaptive routing and key decisions such as Chosen by weight, next to the request table

These values are stored in the log's metadata, under keys that start with bifrost_alb_. You can filter on them through the [logs API](https://docs.getbifrost.ai/api-reference/logging/get-logs.md) with a metadata_ parameter, such as metadata_bifrost_alb_decision=pinned_rerouted, or read them from [log exports](by-subject/bifrost/enterprise/bifrost-enterprise-log-exports.md).

## In the request logs (cont. 1)

| Metadata key | Values |
| - | - |
| bifrost_alb_decision | How the provider was decided: selected, recheck, pinned, pinned_rerouted, pinned_kept_failed, pinned_no_alternative, pinned_recheck, session_affinity, breaker_redirect, no_candidates, selection_failed, disabled |
| bifrost_alb_key_decision | How the key was decided: weighted, probe, recheck, failover, rule_pinned, caller_pinned, static, single |
| bifrost_alb_direction_state | The provider's state: healthy, degraded, failed |
| bifrost_alb_route_state | The key's state: healthy, degraded, recovering, failed, unknown |
| bifrost_alb_failure_class | How the attempt failed, as [classified](https://docs.getbifrost.ai/features/retries-and-fallbacks.md#how-failures-are-classified) |
| bifrost_alb_rerouted | true when the request was moved off the provider it named |
| bifrost_alb_reroute_target | Where a redirected request went: pool or fallbacks |
| bifrost_alb_fallback_added | true when the attempt ran on a fallback adaptive routing added |
| bifrost_alb_requested_provider, bifrost_alb_requested_model | The provider and model the request named |
| bifrost_alb_refined_model | The model name adaptive routing used for the provider |
| bifrost_alb_excluded_providers, bifrost_alb_excluded_keys | Providers and keys passed over, with why |
| bifrost_alb_region | The region of the node that routed the request |

Provider-level fields are on a request's first attempt. Key-level fields describe the last key picked for each attempt.

## Common cases

Each case below is an illustration that puts the case's rows from the dashboard timeline above its row on the Incidents page.
