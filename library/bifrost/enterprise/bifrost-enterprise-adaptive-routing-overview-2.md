---
title: "Adaptive Routing: Where it fits"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/adaptive-routing/overview.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Adaptive Routing: Where it fits."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-adaptive-routing-overview.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-adaptive-routing-overview-3.md
---

# Adaptive Routing

> Source: https://docs.getbifrost.ai/enterprise/adaptive-routing/overview.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Adaptive Routing: Where it fits.

## Where it fits

Adaptive routing runs after routing rules and virtual keys, and before session affinity. See with other routing features for how they combine.

> [card] [How It Works](by-subject/bifrost/enterprise/bifrost-enterprise-adaptive-routing-how-it-works.md)
>
> Provider and key states, requests that name a provider, and how held keys are checked and released.

> [card] [Incidents & Monitoring](by-subject/bifrost/enterprise/bifrost-enterprise-adaptive-routing-incidents-and-monitoring.md)
>
> Read the dashboard, work through incidents, and follow a request in the logs.

## Settings

The scoring, thresholds and wait times are tuned in Bifrost and are not configurable. The settings decide what adaptive routing is allowed to change, and how it records history.

| Setting (UI) | Key | Default |
| - | - | - |
| Adaptive Provider Selection | direction_selection_enabled | On |
| Adaptive Key Selection | route_selection_enabled | On |
| Add Fallbacks When a Provider Is Named | append_fallbacks_to_pinned | Off |
| Redirect Away from Failing Providers | reroute_failed_directions | Off |
| Redirect To | reroute_target | pool |
| Skip Failing Fallbacks | prune_failed_fallbacks | Off |
| Record Routing History | history_enabled | On |
| History Retention (days) | history_retention_days | 7 (1 to 30) |
| Save Routing State Every (seconds) | snapshot_persist_interval_seconds | 300 (5 to 86400) |

Every setting applies at once on every node, except the retention, which is read when Bifrost starts.

## Changing settings

> [tab] Web UI
>
> Open Adaptive Routing > Settings in the sidebar. Saving applies the settings to every node in the cluster.
>
> The Adaptive Routing settings page with the provider and key selection switches, the fallback and redirect switches with the Redirect To choice, Record Routing History, History Retention and Save Routing State Every

> [tab] API
>
> Read and update the settings at /api/adaptive-routing/config. Reading needs AdaptiveRouter: View and updating needs AdaptiveRouter: Update (see [RBAC](by-subject/bifrost/enterprise/bifrost-enterprise-rbac.md)).
>
> ```bash theme={null}
> # Read the current settings
> curl http://localhost:8080/api/adaptive-routing/config \
>   -H "Authorization: Bearer $API_KEY"
>
> # Update the settings: send every field
> curl -X PUT http://localhost:8080/api/adaptive-routing/config \
>   -H "Authorization: Bearer $API_KEY" \
>   -H "Content-Type: application/json" \
>   -d '{
>     "direction_selection_enabled": true,
>     "route_selection_enabled": true,
>     "append_fallbacks_to_pinned": false,
>     "reroute_failed_directions": true,
>     "reroute_target": "pool",
>     "prune_failed_fallbacks": false,
>     "history_enabled": true,
>     "history_retention_days": 7,
>     "snapshot_persist_interval_seconds": 300
>   }'
> ```
>
> > [!WARNING]
> >
> > PUT replaces every setting. A switch left out of the body is turned off, and a missing history_retention_days or snapshot_persist_interval_seconds is rejected with 400. Read the settings first and send them all back with your change.
>
> For every field, see the [API Reference](https://docs.getbifrost.ai/api-reference/adaptive-routing/get-adaptive-routing-settings.md).

## Changing settings (cont. 1)

> [tab] config.json
>
> Add a top-level load_balancer_config block. Only the keys you list are applied; the rest keep their defaults.
>
> ```json theme={null}
> {
>   "load_balancer_config": {
>     "reroute_failed_directions": true,
>     "reroute_target": "fallbacks",
>     "history_retention_days": 14
>   }
> }
> ```
>
> Out-of-range numbers are brought into range: snapshot_persist_interval_seconds to between 5 and 86400, and history_retention_days to between 1 and 30. A negative interval and a retention of 0 or less are ignored.
>
> > [!NOTE]
> >
> > Settings saved from the dashboard or the API are stored in the database and take precedence over config.json. After the first save, change the settings there.
