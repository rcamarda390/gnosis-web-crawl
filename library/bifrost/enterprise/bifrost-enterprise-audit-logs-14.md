---
title: "Audit Logs: How Archival Works"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/audit-logs.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Audit Logs: How Archival Works."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-audit-logs.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-audit-logs-13.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-audit-logs-15.md
---

# Audit Logs

> Source: https://docs.getbifrost.ai/enterprise/audit-logs.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Audit Logs: How Archival Works.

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
