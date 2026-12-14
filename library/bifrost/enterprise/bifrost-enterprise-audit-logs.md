---
title: "Audit Logs"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/audit-logs.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Audit Logs."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-audit-logs-2.md
---

# Audit Logs

> Source: https://docs.getbifrost.ai/enterprise/audit-logs.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Audit Logs.

> Track administrative activity in Bifrost Enterprise with signed audit events, filtering, and export support.

## Overview

Audit Logs in Bifrost Enterprise record administrative activity so operators can review who changed what, when it happened, and which resource was affected.

Audit log entries can be signed with an HMAC key, retained for a configurable number of days, viewed in the dashboard, and exported for downstream review.

Audit logs screen

### Key Features

| Feature | Description |
| - | - |
| Signed events | Configure an HMAC key so audit entries can be verified. |
| Dashboard review | View audit entries from the Audit Logs workspace page. |
| Filtering | Filter by search text, action, outcome, severity, event name, and date range. |
| Change diffs | Each management change records a named event and a before/after diff, with secrets redacted. |
| Export | Export matching entries as JSON, JSON Lines, or Syslog when the user has download permission. |
| Retention | Configure how long audit log entries are kept. |
| IP omission | Keep the audit trail without recording client IP addresses. |
| Legacy view | Read audit events recorded in the config store before they moved to the log store. |
| SIEM connectors | Stream events to Splunk, Sumo Logic or Amazon Security Lake as they happen. See [Audit log connectors](by-subject/bifrost/enterprise/bifrost-enterprise-audit-log-connectors-overview.md). |
| Object storage archival | Periodically archive audit events to S3/GCS in time-windowed, size-bounded JSONL objects for long-term, off-box, compliance-grade retention. |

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
| disabled | boolean | When true, audit logging is turned off. Default: false. |
| hmac_key | string | HMAC secret key used to sign audit events. Minimum 32 bytes. Supports env. prefix for environment variables (e.g. env.AUDIT_HMAC_KEY). Acts as the key with ID default. See Signing keys. |
| hmac_keys | array | Named signing keys, each { "id": "...", "key": "..." }. id is 1 to 32 letters, digits, - or _. key is at least 32 bytes and supports env.. Keep retired keys here so their rows still verify. |
| active_key_id | string | ID of the key that signs new rows. Required when more than one key is configured. |
| retention_days | integer | Days to retain audit log entries in the database. 0 disables retention-based cleanup. Does not affect archived objects (see Archiving to Object Storage). |
| omit_ip_addresses | boolean | When true, audit logs stop recording client IP addresses and never return them. Every other field is kept. Default: false. See Omitting IP Addresses. |
| include_reads | boolean | When true, every GET request is audited. When false, reads are audited only when they disclose a secret or export data. Default: false. See What gets recorded. |
| connectors | array | Optional. Audit log connectors that stream events to Splunk, Sumo Logic or Amazon Security Lake. See [Audit log connectors](by-subject/bifrost/enterprise/bifrost-enterprise-audit-log-connectors-overview.md). |
| object_storage | object | Optional. When set, archives audit events to S3/GCS in addition to the database. Setting it is what enables archival — there is no separate on/off flag. See Archiving to Object Storage. |
