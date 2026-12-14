---
title: "Audit Logs: Omitting IP Addresses"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/audit-logs.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Audit Logs: Omitting IP Addresses."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-audit-logs.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-audit-logs-10.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-audit-logs-12.md
---

# Audit Logs

> Source: https://docs.getbifrost.ai/enterprise/audit-logs.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Audit Logs: Omitting IP Addresses.

## Omitting IP Addresses

Some deployments can't record where employees connect from. Employee privacy law and works council agreements, common in Germany, often rule it out. Set omit_ip_addresses to keep the audit trail without IPs:

```json theme={null}
{
  "audit_logs": {
    "hmac_key": "env.AUDIT_HMAC_KEY",
    "retention_days": 365,
    "omit_ip_addresses": true
  }
}
```

With the setting on:

* The gateway never reads the client IP (X-Forwarded-For, X-Real-IP or the socket address) for audit events. New rows have an empty request_ip and initiator host.
* The initiator, action, target, path, method, user agent, outcome and duration are still recorded. HMAC signatures don't cover the IP fields, so signature verification keeps working.
* IPs in rows written before you turned the setting on are hidden from the list and detail APIs, the dashboard and every export format.
* Search no longer matches on IP, IP filters are ignored, and the filter data endpoint returns no request IPs. Otherwise a caller could filter older rows by an address to learn who used it.
* Events that object storage archival copies after the change carry no IP, including events from older rows.

> [!WARNING]
>
> Turning the setting on doesn't delete IPs that are already stored. Older database rows keep them until retention_days removes those rows. Archive objects already written to object storage also keep them. If your agreement requires those IPs to be erased, clear the request_ip and initiator_host columns of enterprise_audit_logs yourself, and apply your bucket's lifecycle or deletion rules to existing archives.

Turning the setting off again resumes IP recording for new events. Rows written while it was on stay without IPs.

## Viewing Audit Logs

Open Governance > Audit Logs in the Bifrost dashboard.

The table shows:

| Column | Description |
| - | - |
| Time | When the event occurred. |
| Event | The event name, such as virtual_key.updated. A shield marks events with severity high. |
| Action | The operation performed, such as create, update, delete, authenticate, authorize, export, or import. |
| Outcome | The result of the operation: success, failure, or pending. |
| Initiator | The user, API key, or system actor that initiated the action. |
| Target | The resource affected by the action. |
| Path | The request method and path, when available. |
| IP | The request IP address, when available. Always empty when omit_ip_addresses is on. |
| Duration | Request duration in milliseconds, when available. |

You can search by initiator, target, IP, or path, and filter by event, action, outcome, severity, start date, and end date. With omit_ip_addresses on, search skips IPs and the IP filter disappears. The API filters by event name with event_name or event_names.

## Viewing an event

Click a row to open the event. The event ID goes into the page URL as audit_log=, so you can share a link that opens straight to it. The event view shows:

* Changes. Each changed field with its value before and after. Paths read as labels, such as "Budgets › 1 › Max limit", with the raw path on hover. Secret fields read "Changed, value hidden". Events recorded before Bifrost dropped bookkeeping fields from diffs keep those fields behind a "Show internal fields" toggle.
* Who. The initiator, auth method, on-behalf-of user, session reference and IP address.
* Target and request. The target's name and type, and the request path, request ID, duration, user agent and event ID. IDs have copy buttons.
* Integrity. A Verify signature button that checks the event's signature and reports the key it was signed with, or why it couldn't be verified.

Press the up and down arrow keys, or K and J, to move to the previous or next event. At either end of the page the view loads the neighbouring page.
