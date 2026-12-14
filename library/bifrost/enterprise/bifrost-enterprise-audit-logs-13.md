---
title: "Audit Logs: Migrating older audit events"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/audit-logs.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Audit Logs: Migrating older audit events."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-audit-logs.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-audit-logs-12.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-audit-logs-14.md
---

# Audit Logs

> Source: https://docs.getbifrost.ai/enterprise/audit-logs.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Audit Logs: Migrating older audit events.

## Migrating older audit events

#### Why audit events moved

The config store holds the gateway's own configuration: providers, keys, users, roles and settings. Audit events are different. They are written on every management change, never updated, and on a busy deployment the audit table grows into the largest table in that database. Backups, restores and schema migrations of the config store then take longer because of data the gateway never reads to serve a request.

The log store is built for that kind of data. It already holds request logs, which are append-only and read by time range, and on ClickHouse it stores large volumes cheaply. Moving audit events there keeps the config store small.

#### What changed

| | Before v2.3.3 | From v2.3.3 |
| - | - | - |
| Database | Config store | Log store (Postgres or ClickHouse) |
| Table | enterprise_audit_logs | enterprise_audit_events |

The new table has the same columns as the old one, with the same names and meanings:

id, type_uri, event_type, event_time, event_name, action, outcome, severity, initiator_id, initiator_type, initiator_name, initiator_host, target_id, target_type, target_name, observer_id, observer_name, reason_code, reason_type, reason_message, attachments, changes, tags, request_method, request_path, request_ip, user_agent, request_id, session_id, auth_method, on_behalf_of_id, duration, signature, created_at.

Event names, actions, outcomes, severities and the changes diff format are unchanged, so the event reference applies to both tables. A row moved from one table to the other keeps its signature, and Verify signature checks it against the same signing keys.

A few details differ by database:

## Migrating older audit events (cont. 1)

* On Postgres, the indexes have different names from the old table's. Postgres index names are unique per schema, and the config store and log store can share one database.
* On ClickHouse, event_time and created_at are DateTime64(6, 'UTC'). Signatures cover event_time to the microsecond, so a coarser column would fail verification. The table also has a ver column for ClickHouse's own deduplication, partitions by month and has no TTL. Retention stays under retention_days.

#### Moving older events

Bifrost does not move older events on its own, and nothing is lost if you never move them. They stay readable in the legacy view until retention removes them.

To bring them into the default view, so you can search or export the whole trail in one place, contact the Bifrost team for the audit log migration script. Tell us which databases your config store and log store use, whether they share a database, and roughly how many audit events you have. We will help you plan the move for your deployment.

## Upgrading a cluster

During a rolling upgrade, nodes still on an older version keep writing to the config store. Those events show only in the legacy view. Once every node runs v2.3.3, all new events go to the log store.

## API

Pass source=legacy to read the config store's table:

* GET /api/governance/audit-logs
* GET /api/governance/audit-logs/filterdata
* GET /api/governance/audit-logs/export
* GET /api/governance/audit-logs/{id}
* GET /api/governance/audit-logs/{id}/verify

Without it, or with any other value, these endpoints read the log store's table. When there is no separate legacy table, source=legacy is ignored.

GET /api/governance/audit-logs/sources returns {"legacy": true} when a legacy table with events can be read, and {"legacy": false} otherwise.

## Event type URI

Every audit event has a typeURI field. New events use https://getbifrost.ai/schemas/auditlog.json. Older events keep http://schemas.bifrost.io/audit/api/v1.

Stored events are not rewritten, so exports and searches that cover both periods return both values. If a SIEM rule matches on typeURI, make it accept both.
