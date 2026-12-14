---
title: "Audit Logs: Archiving to Object Storage"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/audit-logs.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Audit Logs: Archiving to Object Storage."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-audit-logs.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-audit-logs-13.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-audit-logs-15.md
---

# Audit Logs

> Source: https://docs.getbifrost.ai/enterprise/audit-logs.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Audit Logs: Archiving to Object Storage.

## Archiving to Object Storage

By default, audit events live only in the database, which is the source of truth for everything you see in the dashboard (viewing, filtering, HMAC verification, and export). Databases, however, are not ideal for multi-year compliance retention or off-box durability.

When you configure object_storage, a background job additionally copies every audit event to an S3-compatible bucket (S3, GCS, MinIO, R2), one time window at a time. This is a copy, not an offload: the full event ends up in both the database and object storage, so each store holds a complete, independent copy.

> [!NOTE]
>
> This differs from [Log Exports](by-subject/bifrost/enterprise/bifrost-enterprise-log-exports.md), where object storage *offloads* the heavy request/response payload out of the database. For audit logs, object storage is a complete mirror — the database is never trimmed of data by enabling it.

## Database vs. Object Storage

| Concern | Database | Object Storage |
| - | - | - |
| Role | Source of truth | Durable archive |
| Used by dashboard / API / export / HMAC verify | Yes | No |
| Contents | Full event | Full event (identical copy) |
| Retention | Governed by retention_days | Governed by your bucket's lifecycle rules |
| When populated | Immediately (buffered, sub-second) | Only when object_storage is configured, going forward (no backfill), and only once a window closes — so the archive trails the database by at least archive_interval + archive_grace_period |

Because the two are decoupled, the archive can outlive the database: once retention_days deletes an old row, its object in the bucket is left untouched. Use S3 Object Lock / WORM and bucket lifecycle rules to govern how long the archive is kept.

> [!WARNING]
>
> Retention and archival are independent loops — the cleaner deletes by age and does not wait for a window to be archived. Keep retention_days comfortably larger than archive_interval + archive_grace_period, or rows may be deleted from the database before they are ever copied to the bucket. With the defaults (24h window, 15m grace) the shortest safe setting is retention_days: 2; retention_days: 1 races the archiver.

## How Archival Works

Archival runs as a periodic background job, not as part of the request path. Time is divided into fixed windows of archive_interval, and each closed window is archived as a unit, in order:

1. A window closes. The window [start, end) becomes eligible only once end is further in the past than archive_grace_period. The grace period absorbs clock skew and rows that land slightly late, so a window is not archived while events may still be arriving for it.
2. A job is enqueued. One job archives one window. Job IDs derive from the window bounds, so in a multi-node cluster every node can tick while exactly one job row is created and exactly one node runs it — no leader election or lock is involved.
3. Rows are streamed into part objects. Committed rows in the window are streamed from the database and encoded as JSON Lines. A new part is rolled each time the accumulated uncompressed JSONL crosses archive_max_object_bytes; a part boundary never splits a JSON line.
4. A manifest commits the window. After every part has been durably stored, a manifest.json listing exactly those parts is written. The manifest is the commit point — only once it lands does the archival watermark advance to end, making the next window eligible.

Objects for a window live under a single window prefix:

```
{prefix}/audit-logs/{YYYY}/{MM}/{DD}/{start}-{end}/part-00000.jsonl[.gz]
{prefix}/audit-logs/{YYYY}/{MM}/{DD}/{start}-{end}/manifest.json[.gz]
```

For example, with "prefix": "acme-prod", "compress": true, and a 24h interval:

```
acme-prod/audit-logs/2026/07/14/20260714T000000Z-20260715T000000Z/part-00000.jsonl.gz
acme-prod/audit-logs/2026/07/14/20260714T000000Z-20260715T000000Z/part-00001.jsonl.gz
acme-prod/audit-logs/2026/07/14/20260714T000000Z-20260715T000000Z/manifest.json.gz
```
