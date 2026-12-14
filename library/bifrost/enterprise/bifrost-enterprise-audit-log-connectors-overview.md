---
title: "Audit Log Connectors"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/audit-log-connectors/overview.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Audit Log Connectors."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-audit-log-connectors-overview-2.md
---

# Audit Log Connectors

> Source: https://docs.getbifrost.ai/enterprise/audit-log-connectors/overview.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Audit Log Connectors.

> Stream Bifrost Enterprise audit events to Splunk, Sumo Logic, or Amazon Security Lake as they happen.

## Overview

Audit log connectors send every [audit event](by-subject/bifrost/enterprise/bifrost-enterprise-audit-logs.md) to a SIEM or security data lake shortly after it is recorded: within a few seconds for Splunk and Sumo Logic, and on the next flush for Security Lake, which is every 5 minutes by default. Your security team can then alert on, search, and retain the audit trail in the tools they already use.

Bifrost has three connectors:

| Connector | type value | What Bifrost sends | Setup |
| - | - | - | - |
| [Splunk](by-subject/bifrost/enterprise/bifrost-enterprise-audit-log-connectors-splunk.md) | splunk | JSON events to an HTTP Event Collector (HEC) | HEC URL and token |
| [Sumo Logic](by-subject/bifrost/enterprise/bifrost-enterprise-audit-log-connectors-sumo-logic.md) | sumologic | JSON lines to an HTTP Logs & Metrics Source | Source URL |
| [Amazon Security Lake](by-subject/bifrost/enterprise/bifrost-enterprise-audit-log-connectors-security-lake.md) | securitylake | OCSF API Activity records as Parquet objects in S3 | Custom source location, provider role and external ID |

You can turn on any combination of them. Each connector receives its own copy of every event.

Connectors add to the audit log. They do not replace it. Bifrost keeps writing every event to its own store and to [object storage archives](by-subject/bifrost/enterprise/bifrost-enterprise-audit-logs.md) when those are configured, so the dashboard and exports keep working whatever a connector does.

> [!NOTE]
>
> Connectors forward events recorded after they are turned on. They do not backfill older events. To move history into a SIEM, [export](by-subject/bifrost/enterprise/bifrost-enterprise-audit-logs.md) it from the dashboard and import the file.

## Set up a connector in the dashboard

1. Open Audit Logs and select Connectors in the page header.
2. Pick the connector from the list on the left.
3. Fill in its settings. Each connector page below lists the fields.
4. Select Send test event to send one synthetic event with the settings in the form. Nothing is saved yet. The test event has the tag bifrost_connector_test, so you can find it at the destination and filter it out of dashboards.
5. Turn on Enabled and select Save.

Saving a connector applies it on every node in a cluster. There is no restart.

Audit log connectors page with the Splunk connector selected

A Splunk connector defined in config.json and since edited in the dashboard. The status card shows cluster-wide totals.

Viewing connectors needs the View permission on the AuditLogs resource. Saving and sending test events need Update. See [Roles and permissions](by-subject/bifrost/enterprise/bifrost-enterprise-rbac.md).
