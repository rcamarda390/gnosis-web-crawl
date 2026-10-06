---
title: "Storage: Materialized View Refresh Interval (PostgreSQL only)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/config-json/storage.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Storage: Materialized View Refresh Interval (PostgreSQL only)."
relates_to: ["bifrost-deployment-guides-config-json-storage", "bifrost-deployment-guides-config-json-storage-3", "bifrost-deployment-guides-config-json-storage-5"]
---

# Storage

> Source: https://docs.getbifrost.ai/deployment-guides/config-json/storage.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Storage: Materialized View Refresh Interval (PostgreSQL only).

## Materialized View Refresh Interval (PostgreSQL only)

The PostgreSQL logs store backs the dashboard's stats and histograms with materialized views, refreshed in the background. The default cadence is **1 minute**, which keeps dashboard data near real-time but issues a `REFRESH MATERIALIZED VIEW CONCURRENTLY` every minute — an expensive operation that can be too aggressive on smaller or CPU-constrained database instances.

Set `matview_refresh_interval` (Go duration string) to slow down refreshes when near-real-time accuracy isn't critical:

```json theme={null}
{
  "logs_store": {
    "enabled": true,
    "type": "postgres",
    "config": {
      "host": "env.PG_HOST",
      "port": "5432",
      "user": "env.PG_USER",
      "password": "env.PG_PASSWORD",
      "db_name": "bifrost",
      "ssl_mode": "require",
      "matview_refresh_interval": "5m"
    }
  }
}
```

| Field | Default | Description |
| - | - | - |
| `matview_refresh_interval` | `"1m"` | How often to refresh dashboard materialized views. Accepts any Go duration string (`"1m"`, `"5m"`, `"1h"`); positive values below `5s` are clamped up to `5s`. Set `"off"` or a zero duration (`"0s"`) to disable matview maintenance entirely. |

**Notes**

* Refreshes are already **activity-gated**: when no INSERT/UPDATE/DELETE has hit the `logs` table since the last refresh, the scheduled tick short-circuits without touching the views. So idle clusters don't pay for the configured cadence — they only pay when there's actual log activity.
* Dashboard freshness lag will be **at most** the configured interval. Stats and histograms over the last 24 hours come straight from the raw `logs` table (no matview), so short-window dashboards stay real-time regardless of this setting.
* A 10-minute safety-net refresh runs even on totally idle clusters so the rolling 30-day filter dropdown window evicts aged-out values.

**When to raise it:**

## Materialized View Refresh Interval (PostgreSQL only) (cont. 1)

* Your database instance is CPU-constrained and matview refreshes are showing up as a hot consumer.
* Your team mostly looks at multi-day trends, not minute-by-minute dashboards.

**When to leave it at the default:**

* The database has consistent CPU headroom.
* Operators rely on near-real-time dashboards (e.g. live incident triage).

**When to turn it off:**

* You don't use the Bifrost dashboard (e.g. Bifrost runs headless behind your own observability stack). With `"off"`, the views are neither created nor refreshed, and any dashboard query transparently uses the raw tables.
