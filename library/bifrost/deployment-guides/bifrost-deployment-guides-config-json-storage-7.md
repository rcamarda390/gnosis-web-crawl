---
title: "Storage: Materialized View Refresh Interval (PostgreSQL only) (cont. 4)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/config-json/storage.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Storage: Materialized View Refresh Interval (PostgreSQL only) (cont. 4)."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-storage.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-storage-6.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-storage-8.md
---

# Storage

> Source: https://docs.getbifrost.ai/deployment-guides/config-json/storage.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Storage: Materialized View Refresh Interval (PostgreSQL only) (cont. 4).

## Materialized View Refresh Interval (PostgreSQL only) (cont. 4)

Schema migrations pause materialized-view refreshes on every replica for as long as they run. On a large logs table a single refresh pass can take many minutes, and while it runs it holds a snapshot that every CREATE INDEX CONCURRENTLY in the database waits on, plus a lock that ALTER TABLE logs cannot get past. The pause works during a rolling upgrade too: older replicas skip their refresh when the migrating pod holds the refresh lock.

A refresh pass that is already running when migrations start is given migration_matview_cancel_after to finish. After that its REFRESH statements are cancelled. A cancelled concurrent refresh rolls back harmlessly: the view keeps its previous contents and is refreshed again once migrations finish. Sessions are never terminated, and nothing other than a REFRESH MATERIALIZED VIEW is ever cancelled.

| Field | Default | Description |
| - | - | - |
| migration_matview_cancel_after | "60s" | How long migrations (log store, config store and enterprise) wait for an in-flight refresh pass before cancelling it. Config store migrations read it from logs_store in config.json; if the log store is configured only through the UI/database, config store migrations use the 60s default because they run before that configuration can be read. Accepts a Go duration string. Set "off" to never cancel: migrations then wait for the pass to end on its own, and if it can't be paused within 10 minutes they proceed without the pause. |

#### Lock waits during upgrades

## Materialized View Refresh Interval (PostgreSQL only) (cont. 5)

A migration that alters a table (ALTER TABLE logs ADD COLUMN, for example) needs an exclusive lock, which it only gets in a gap between other sessions' queries on that table. Each attempt waits at most 5 seconds, then the step backs off and retries. The first timeout logs the sessions holding the table, with a pg_cancel_backend hint, so an operator can cancel an old replica's long read instead of waiting it out. When the budget runs out the process exits and the next start retries from where it left off.

| Field | Default | Description |
| - | - | - |
| migration_lock_retry_budget | "10m" | How long one migration step keeps retrying after lock timeouts. Set on config_store.config for config store and enterprise migrations and on logs_store.config for log store migrations. Accepts a Go duration string. Raise it on large deployments where older replicas run long queries during a rolling upgrade, and keep the Kubernetes startup probe (startupProbe in the Helm chart, 30 minutes by default) at least as long, or the pod is killed before the budget is spent. |

> [!NOTE]
>
> Upgrading to a release without this pause (for example 2.2.x to 2.3.0) on a large log store: the old replicas keep refreshing and the new pods' migrations can stall behind them. Before you roll, either restart the old replicas with matview_refresh_interval set to "off" (restore it after the upgrade), or have an operator cancel REFRESH MATERIALIZED VIEW statements from the old pods with pg_cancel_backend while the new pods migrate.
