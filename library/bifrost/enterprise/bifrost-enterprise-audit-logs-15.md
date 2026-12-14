---
title: "Audit Logs: How Archival Works (cont. 1)"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/audit-logs.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Audit Logs: How Archival Works (cont. 1)."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-audit-logs.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-audit-logs-14.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-audit-logs-16.md
---

# Audit Logs

> Source: https://docs.getbifrost.ai/enterprise/audit-logs.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Audit Logs: How Archival Works (cont. 1).

## How Archival Works (cont. 1)

| Key segment | Meaning |
| - | - |
| {prefix} | The configurable base path from object_storage.prefix (default bifrost). |
| audit-logs | Fixed segment so audit objects never collide with request logs (logs/, mcp-logs/). |
| {YYYY}/{MM}/{DD} | UTC date of the window's start — enables lifecycle rules and prefix-scoped queries (Athena, SIEM ingestion). |
| {start}-{end} | The window's UTC bounds in compact ISO-8601 (20060102T150405Z), so windows sort chronologically in a bucket listing. |
| part-00000 | Zero-padded part index, ordered. A window has as many parts as archive_max_object_bytes requires. |
| manifest.json | The window's commit record. Written last; see below. |
| .gz | Present only when compress is enabled. |

Every object also carries tags (type, window_start, window_end, count, and part/parts) so lifecycle rules and consumers can select objects without listing and pattern-matching keys. Manifests are tagged type=audit-logs-manifest, parts type=audit-logs.

#### Reading the Archive

Always read a window through its manifest, and ignore any object the manifest does not list. A retried window can leave behind an orphaned part from an earlier attempt; the manifest lists exactly the parts that belong to the window, which is what makes it authoritative.

```json theme={null}
{
  "version": 1,
  "window_start": "2026-07-14T00:00:00Z",
  "window_end": "2026-07-15T00:00:00Z",
  "event_count": 128402,
  "compressed": true,
  "completed_at": "2026-07-15T00:15:04Z",
  "parts": [
    { "key": "acme-prod/audit-logs/2026/07/14/.../part-00000.jsonl.gz", "event_count": 96311, "bytes": 134217508 },
    { "key": "acme-prod/audit-logs/2026/07/14/.../part-00001.jsonl.gz", "event_count": 32091, "bytes": 44821904 }
  ]
}
```

A window that contained no events still gets a manifest, with an empty parts array — a positive record that the window was examined and held nothing. The absence of a manifest means the window is not yet committed, not that it was empty.

## How Archival Works (cont. 2)

#### Delivery Guarantees

| Property | Behavior |
| - | - |
| Archive-only | The job never deletes database rows. Retention stays governed by retention_days. |
| At-least-once | A window commits only after its manifest is durably written, so a crash re-runs the window. Object uploads are retried (3 attempts, exponential backoff), and a window that fails outright is retried on the next pass with the watermark left untouched — archival does not skip ahead past a failure. |
| Contiguous | Exactly one window is in flight at a time, so committed windows never skip a gap. |
| First complete write wins | Once a window has a manifest, a retry keeps the committed archive as-is. Fields enriched *after* a window was committed are deliberately not re-archived. |
| No backfill | On first run a marker records the starting watermark. Audit events written before you enabled object_storage are never copied to the bucket. |

> [!NOTE]
>
> Unlike the earlier per-flush implementation, archival is no longer best-effort — a failed upload is retried rather than logged and dropped, and the watermark will not advance past a window that did not commit. The database nevertheless remains the source of truth: it is what the dashboard, API, export, and HMAC verification read, and it is written independently of whether the bucket is reachable. Object-storage problems delay the archive; they never block audit logging or request handling.

#### Tuning
