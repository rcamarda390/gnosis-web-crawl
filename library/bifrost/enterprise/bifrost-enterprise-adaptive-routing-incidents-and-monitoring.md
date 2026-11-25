---
title: "Incidents and Monitoring"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/adaptive-routing/incidents-and-monitoring.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Incidents and Monitoring."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-adaptive-routing-incidents-and-monitoring-2.md
---

# Incidents and Monitoring

> Source: https://docs.getbifrost.ai/enterprise/adaptive-routing/incidents-and-monitoring.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Incidents and Monitoring.

> Read the adaptive routing dashboard, work through incidents, follow a request in the logs, and recognise the common cases.

Adaptive routing records what it saw and what it changed on every node. The Dashboard shows that history over time, Incidents lists every problem it found, and each request log shows what adaptive routing decided for that request.

## What is recorded

* Every minute, each node records the state of every provider and key it routes, including any hold.
* As it happens, each node records state changes, holds, checks and releases, edits to keys and providers, and changes to the adaptive routing settings.
* History is stored in the logs database, so it needs a Postgres or ClickHouse log store.
* History is kept for History Retention (days), 7 by default. The cluster leader deletes older history once a day.
* With Record Routing History off, nothing new is recorded and the dashboard shows the time since as No data. Routing is the same either way, and what adaptive routing decided for each request is still written to its request log.

Both settings are on the [settings page](by-subject/bifrost/enterprise/bifrost-enterprise-adaptive-routing-overview.md).

## The dashboard

Open Adaptive Routing > Dashboard in the sidebar. The dashboard and the incidents page need AdaptiveRouter: View (see [RBAC](by-subject/bifrost/enterprise/bifrost-enterprise-rbac.md)).

The Adaptive Routing dashboard with Refresh, Live and the time window, four figures for incidents, requests saved, requests failed and requests chosen by adaptive routing, and the Health over time timeline with an incidents lane and one row per provider and model

Live refreshes the dashboard every minute. The time window offers the last hour, 6 hours, 24 hours, 7 days and 30 days, limited to the history retention, or a custom range. The Filters panel narrows everything on the page by provider, model, region, node, held-key reason, or to Held now only.

## Figures

| Figure | What it counts |
| - | - |
| Incidents detected | Distinct problems seen on a provider and model or on a key. A problem seen on several nodes counts once. The line below says how many need attention. |
| Requests saved | Requests that adaptive routing redirected to a healthy provider, or that a fallback it added served. Retries and fallbacks you configured yourself are not counted. |
| Requests failed | Requests that failed, grouped by cause in its details. The line below says how many were kept on a failing provider because redirecting is off. Request errors and cancellations by the caller are left out. |
| Chosen by adaptive routing | The share of requests whose provider adaptive routing picked, rather than the request, a rule or the virtual key naming it. Its details also show how keys were picked for each attempt. |

Click a figure for its breakdown.
