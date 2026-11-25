---
title: "Storage: Materialized View Refresh Interval (PostgreSQL only) (cont. 2)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/config-json/storage.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Storage: Materialized View Refresh Interval (PostgreSQL only) (cont. 2)."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-storage.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-storage-5.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-storage-7.md
---

# Storage

> Source: https://docs.getbifrost.ai/deployment-guides/config-json/storage.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Storage: Materialized View Refresh Interval (PostgreSQL only) (cont. 2).

## Materialized View Refresh Interval (PostgreSQL only) (cont. 2)

* The whole node disappears. No close reaches the database, so it learns the connection is gone only when TCP keepalives fail (PostgreSQL tcp_keepalives_idle, tcp_keepalives_interval, tcp_keepalives_count; the OS default can be hours).
* The database server cannot run connection checks (PostgreSQL supports them on Linux, macOS, illumos and BSD, not on Windows). Bifrost logs a warning once and keeps the other limits.

In both cases a refresh still stops shortly after matview_refresh_timeout, because the database enforces that limit itself. The first build of the views has no time limit, since it can legitimately run long on a large logs table, so in these cases it runs until it finishes or hits matview_refresh_temp_file_limit. Once the statement ends, the database closes the session after one minute idle, which frees the refresh lock for other replicas.

Notes

## Materialized View Refresh Interval (PostgreSQL only) (cont. 3)

* The interval is a cluster-wide cadence. Every replica runs its own refresh ticker, but each refresh is recorded in the database (matview_refresh_state), and a replica skips any view whose last successful refresh, by any replica, finished less than matview_refresh_interval ago. So adding replicas does not add refreshes, and a pass that takes longer than the interval is followed by a quiet gap of at least the interval rather than an immediate next pass. A failed or cancelled refresh does not count, so that view is retried on the next tick.
* Refreshes are already activity-gated: when no INSERT/UPDATE/DELETE has hit the logs table since the last refresh, the scheduled tick short-circuits without touching the views. So idle clusters don't pay for the configured cadence — they only pay when there's actual log activity.
* Dashboard freshness lag will be at most the configured interval. Stats and histograms over the last 24 hours come straight from the raw logs table (no matview), so short-window dashboards stay real-time regardless of this setting.
* A 10-minute safety-net refresh runs even on totally idle clusters so the rolling 30-day filter dropdown window evicts aged-out values.

When to raise it:

* Your database instance is CPU-constrained and matview refreshes are showing up as a hot consumer.
* Your team mostly looks at multi-day trends, not minute-by-minute dashboards.

When to leave it at the default:

* The database has consistent CPU headroom.
* Operators rely on near-real-time dashboards (e.g. live incident triage).

When to turn it off:

* You don't use the Bifrost dashboard (e.g. Bifrost runs headless behind your own observability stack). With "off", the views are neither created nor refreshed, and any dashboard query transparently uses the raw tables.

#### Materialized views during upgrades
