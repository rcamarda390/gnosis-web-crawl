---
title: "Audit Log Connectors: Delivery status"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/audit-log-connectors/overview.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Audit Log Connectors: Delivery status."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-audit-log-connectors-overview.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-audit-log-connectors-overview-3.md
---

# Audit Log Connectors

> Source: https://docs.getbifrost.ai/enterprise/audit-log-connectors/overview.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Audit Log Connectors: Delivery status.

## Delivery status

Each connector page shows its status:

| Field | Meaning |
| - | - |
| State | active, disabled, or error when the connector could not start with its saved settings. |
| Sent | Events the destination accepted since the connector was last saved. |
| Dropped | Events Bifrost gave up on since the connector was last saved. A failed test event also counts. |
| Last success | When the destination last accepted a batch. |
| Last error | The most recent delivery error, such as destination answered 403 or put object: AWS error AccessDenied. |

Sent and Dropped add up the counts of every node in the cluster, so every node shows the same numbers. Each node adds its counts every 5 seconds. Saving the connector starts both counters from zero.

## Auditing connector changes

Saving a connector records an audit.connector_updated event with severity high, with the settings before and after the change and secrets masked. Redirecting or turning off the audit stream is as sensitive as turning off audit logging, so alert on this event.
