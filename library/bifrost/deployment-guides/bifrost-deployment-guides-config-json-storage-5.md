---
title: "Storage: Client IP capture"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/config-json/storage.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Storage: Client IP capture."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-storage.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-storage-4.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-storage-6.md
---

# Storage

> Source: https://docs.getbifrost.ai/deployment-guides/config-json/storage.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Storage: Client IP capture.

## Client IP capture

Set capture_client_ip to true to record the caller's IP on LLM, MCP and relay logs in the client_ip field. Bifrost takes the leftmost X-Forwarded-For value, then X-Real-IP, and falls back to the TCP peer address when neither header is present. This is the same order enterprise audit logs use. The caller sends these headers and Bifrost does not verify them. For an address you can trust, put Bifrost behind a proxy that overwrites both headers, and block direct access to Bifrost so no request can skip the proxy.

It defaults to false. When it's off, new logs leave client_ip empty in the logs database, the API, CSV exports and object storage. Turning it off doesn't clear addresses already recorded: logs written while it was on keep their values until log retention deletes those rows. With log retention off, the addresses stay until you delete the logs yourself. The setting is read at startup, so restart Bifrost after changing it. The user email field doesn't depend on this setting.

```json theme={null}
{
  "logs_store": {
    "enabled": true,
    "type": "postgres",
    "config": { "...": "..." },
    "capture_client_ip": true
  }
}
```

## Materialized View Refresh Interval (PostgreSQL only)

The PostgreSQL logs store backs the dashboard's stats and histograms with materialized views, refreshed in the background. The default cadence is 1 minute, which keeps dashboard data near real-time but issues a REFRESH MATERIALIZED VIEW CONCURRENTLY every minute — an expensive operation that can be too aggressive on smaller or CPU-constrained database instances.

Set matview_refresh_interval (Go duration string) to slow down refreshes when near-real-time accuracy isn't critical:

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

## Materialized View Refresh Interval (PostgreSQL only) (cont. 1)

| Field | Default | Description |
| - | - | - |
| matview_refresh_interval | "1m" | How often to refresh dashboard materialized views. Accepts any Go duration string ("1m", "5m", "1h"); positive values below 5s are clamped up to 5s. Set "off" or a zero duration ("0s") to disable matview maintenance entirely. |
| matview_refresh_timeout | 5x the interval, at least "5m" | Maximum time for one refresh pass (min 30s, max 30m). The database also enforces it, so a pass started by a pod that was killed still stops shortly after this time. A pass that times out leaves the views intact but staler. If passes keep timing out, Bifrost logs an error: raise this value or turn maintenance off. |
| matview_refresh_temp_file_limit | unset | Caps the temp files each Postgres process running a materialized view statement may write (Postgres temp_file_limit, for example "10GB"). Size it so that the cap times the parallel workers plus one stays well under the free space on the volume that holds temp files. A refresh over a very large logs table can spill tens of GB, and a full disk fails every query on the server. A refresh that hits the cap fails and the view keeps its previous contents. A first build that hits the cap fails too: Bifrost logs a warning, and that pod's dashboard queries read the raw tables until it restarts. The database role needs superuser or GRANT SET ON PARAMETER temp_file_limit TO <role>; without it the cap is skipped with a warning. |

When a pod stops (restart, scale-down, eviction), it cancels its running refresh and releases the refresh lock before exiting. If the Bifrost process is killed without warning (for example SIGKILL or an OOM kill), PostgreSQL notices the closed connection within about 10 seconds and stops the statement, which frees the lock for other replicas. Two cases take longer:
