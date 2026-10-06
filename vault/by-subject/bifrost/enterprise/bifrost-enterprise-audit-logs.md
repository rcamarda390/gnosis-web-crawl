---
title: "Audit Logs"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/audit-logs.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Audit Logs."
relates_to: ["bifrost-enterprise-audit-logs-2"]
---

# Audit Logs

> Source: https://docs.getbifrost.ai/enterprise/audit-logs.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Audit Logs.

> Track administrative activity in Bifrost Enterprise with signed audit events, filtering, and export support.

## Overview

**Audit Logs** in Bifrost Enterprise record administrative activity so operators can review who changed what, when it happened, and which resource was affected.

Audit log entries can be signed with an HMAC key, retained for a configurable number of days, viewed in the dashboard, and exported for downstream review.

<Frame>
  <img src="https://mintcdn.com/bifrost/QLFHHuNxpXu9WNnT/media/enterprise-audit-logs.png?fit=max&auto=format&n=QLFHHuNxpXu9WNnT&q=85&s=cd4322defeafb750544922bc8d5dd598" alt="Audit logs screen" width="3690" height="2712" data-path="media/enterprise-audit-logs.png" />
</Frame>

### Key Features

| Feature | Description |
| - | - |
| **Signed events** | Configure an HMAC key so audit entries can be verified. |
| **Dashboard review** | View audit entries from the **Audit Logs** workspace page. |
| **Filtering** | Filter by search text, action, outcome, and date range. |
| **Export** | Export matching entries as JSON, JSON Lines, or Syslog when the user has download permission. |
| **Retention** | Configure how long audit log entries are kept. |
| **Object storage archival** | Periodically archive audit events to S3/GCS in time-windowed, size-bounded JSONL objects for long-term, off-box, compliance-grade retention. |

***

## Configuration

```json theme={null}
{
  "audit_logs": {
    "disabled": false,
    "hmac_key": "env.AUDIT_HMAC_KEY",
    "retention_days": 365
  }
}
```

## Configuration Fields

| Field | Type | Description |
| - | - | - |
| `disabled` | boolean | When `true`, audit logging is turned off. Default: `false`. |
| `hmac_key` | string | HMAC secret key used to sign audit events. Minimum 32 bytes. Supports `env.` prefix for environment variables (e.g. `env.AUDIT_HMAC_KEY`). |
| `retention_days` | integer | Days to retain audit log entries **in the database**. `0` disables retention-based cleanup. Does not affect archived objects (see [Archiving to Object Storage](#archiving-to-object-storage)). |
| `object_storage` | object | Optional. When set, archives audit events to S3/GCS in addition to the database. Setting it is what enables archival — there is no separate on/off flag. See [Archiving to Object Storage](#archiving-to-object-storage). |
| `archive_interval` | string | Archival window size, as a Go duration string (e.g. `"6h"`). Also the nominal period of the archival job. Default: `"24h"`. Minimum: `"5m"` (lower values are clamped up). |
| `archive_grace_period` | string | How long a window is held open past its end before it may be archived, absorbing clock skew and late inserts. Must be **strictly less than** `archive_interval`. Default: `"15m"`. |
| `archive_max_object_bytes` | integer | Uncompressed JSONL size at which a new part object is started. Default: `134217728` (128 MiB). Minimum 1 MiB, maximum 4 GiB. |

<Note>
  The three `archive_*` fields only take effect when `object_storage` is configured.

## Configuration Fields (cont. 1)

  `config.schema.json` constrains these fields, so an editor wired to it (via `$schema`) will flag a malformed duration like `"6 hours"` or an out-of-range `archive_max_object_bytes` as you type. The gateway itself does **not** reject such values at startup: each field is normalized independently at runtime, so a value that gets past the schema **falls back to its default or is clamped into range rather than failing startup**. A typo like `"6 hours"` silently yields the 24h default, and `archive_interval: "10s"` is quietly raised to the 5m floor.

  Because a bad value fails quietly rather than loudly, confirm what actually took effect from the startup log line, which reports all three:

  ```
  audit log archive routine started (interval: 24h0m0s, grace: 15m0s, max part size: 134217728 bytes)
  ```
</Note>
