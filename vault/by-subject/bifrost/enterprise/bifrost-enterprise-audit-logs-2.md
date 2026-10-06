---
title: "Audit Logs: Viewing Audit Logs"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/audit-logs.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Audit Logs: Viewing Audit Logs."
relates_to: ["bifrost-enterprise-audit-logs", "bifrost-enterprise-audit-logs-3"]
---

# Audit Logs

> Source: https://docs.getbifrost.ai/enterprise/audit-logs.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Audit Logs: Viewing Audit Logs.

## Viewing Audit Logs

Open **Governance > Audit Logs** in the Bifrost dashboard.

The table shows:

| Column | Description |
| - | - |
| **Time** | When the event occurred. |
| **Action** | The operation performed, such as create, update, delete, authenticate, authorize, export, or import. |
| **Outcome** | The result of the operation: success, failure, or pending. |
| **Initiator** | The user, API key, or system actor that initiated the action. |
| **Target** | The resource affected by the action. |
| **Path** | The request method and path, when available. |
| **IP** | The request IP address, when available. |
| **Duration** | Request duration in milliseconds, when available. |

You can search by initiator, target, IP, or path, and filter by action, outcome, start date, and end date.

## Exporting Audit Logs

Users with `AuditLogs:Download` permission can export the currently filtered audit log results from the dashboard.

Supported export formats:

| Format | Use Case |
| - | - |
| JSON | Structured review or ad hoc processing. |
| JSON Lines | Line-delimited ingestion pipelines. |
| Syslog (RFC 5424) | SIEM or log-forwarding pipelines that accept syslog records. |

## Archiving to Object Storage

By default, audit events live only in the database, which is the source of truth for everything you see in the dashboard (viewing, filtering, HMAC verification, and export). Databases, however, are not ideal for multi-year compliance retention or off-box durability.

When you configure `object_storage`, a background job **additionally** copies every audit event to an S3-compatible bucket (S3, GCS, MinIO, R2), one time window at a time. This is a copy, not an offload: the full event ends up in **both** the database and object storage, so each store holds a complete, independent copy.

<Note>
  This differs from [Log Exports](/enterprise/log-exports), where object storage *offloads* the heavy request/response payload out of the database. For audit logs, object storage is a complete **mirror** — the database is never trimmed of data by enabling it.
</Note>

## Database vs. Object Storage

| Concern | Database | Object Storage |
| - | - | - |
| Role | Source of truth | Durable archive |
| Used by dashboard / API / export / HMAC verify | Yes | No |
| Contents | Full event | Full event (identical copy) |
| Retention | Governed by `retention_days` | Governed by your bucket's lifecycle rules |
| When populated | Immediately (buffered, sub-second) | Only when `object_storage` is configured, **going forward** (no backfill), and only once a window closes — so the archive trails the database by at least `archive_interval + archive_grace_period` |

Because the two are decoupled, the archive can outlive the database: once `retention_days` deletes an old row, its object in the bucket is left untouched. Use S3 Object Lock / WORM and bucket lifecycle rules to govern how long the archive is kept.

<Warning>
  Retention and archival are **independent** loops — the cleaner deletes by age and does not wait for a window to be archived. Keep `retention_days` comfortably larger than `archive_interval + archive_grace_period`, or rows may be deleted from the database before they are ever copied to the bucket. With the defaults (24h window, 15m grace) the shortest safe setting is `retention_days: 2`; `retention_days: 1` races the archiver.
</Warning>
