---
title: "Audit Logs: Exporting Audit Logs"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/audit-logs.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Audit Logs: Exporting Audit Logs."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-audit-logs.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-audit-logs-11.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-audit-logs-13.md
---

# Audit Logs

> Source: https://docs.getbifrost.ai/enterprise/audit-logs.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Audit Logs: Exporting Audit Logs.

## Exporting Audit Logs

Users with AuditLogs:Download permission can export the currently filtered audit log results from the dashboard. The export endpoint enforces the same permission, so a role with only AuditLogs:View gets a 403 from the API as well.

Supported export formats:

| Format | Use Case |
| - | - |
| JSON | Structured review or ad hoc processing. |
| JSON Lines | Line-delimited ingestion pipelines. |
| Syslog (RFC 5424) | SIEM or log-forwarding pipelines that accept syslog records. |

Exported events include the changes diff. With omit_ip_addresses on, exports contain no IP addresses in any format. The syslog clientIP parameter is left out.

## Where audit logs are stored

From v2.3.3, Bifrost writes audit events to the log store when the log store is Postgres or ClickHouse. They go to the enterprise_audit_events table, which keeps a growing audit trail out of the database that holds your gateway configuration.

Events recorded before the upgrade stay where they were, in the config store's enterprise_audit_logs table. Bifrost does not copy or move them.

If the log store is disabled or uses SQLite, nothing changes. Audit events stay in the config store and the dashboard shows no legacy view. Bifrost skips SQLite because each node keeps its own file, so no single node would see the whole audit trail.

## Legacy view

The Legacy view switch on the Audit Logs page reads the config store's table instead of the log store's. It is off by default.

With the switch off, you see events in the log store's enterprise_audit_events table. With it on, you see events in the config store's enterprise_audit_logs table. The two never mix in one list.

The split is by table, not by time. Events recorded during a rolling upgrade by nodes still on an older version land in the legacy view too. See Upgrading a cluster.

The switch appears only when audit events go to the log store and the config store's table still holds at least one event. On a fresh install, or once retention has removed the last legacy event, it is gone.

The switch applies to the whole page: the list, search, filters, the event view, Verify signature and export. Turning it on or off returns you to the first page and closes any open event.

Each viewer has their own setting, saved in their browser. Turning it on changes nothing for other users or for the gateway.

| The legacy view does | The legacy view does not |
| - | - |
| Show events stored in the config store's enterprise_audit_logs table. | Show events stored in the log store's enterprise_audit_events table, or merge both tables into one list. |
| Verify signatures with the same signing keys. Rows keep their original signatures. | Copy, move or change any event. |
| Export legacy events in every format, for users with AuditLogs:Download. | Change where new events are written. They always go to the log store. |
| Respect the same permissions and data access scopes as the default view. | Appear when the log store is disabled or SQLite. |

## Retention and archival

retention_days applies to both tables. Legacy events age out on the same schedule as new ones. With retention on, the legacy view empties by itself once the last event in the config store's table passes the retention window, and the switch disappears.

Archival to object storage reads both tables, so a window that spans the upgrade is archived with events from both. That holds only when object_storage is configured and the window's rows are still in the database when the archiver gets to it. Retention does not wait for archival, so a short retention_days such as 1 can delete rows first. See the warning on retention and archival for the safe minimum.
