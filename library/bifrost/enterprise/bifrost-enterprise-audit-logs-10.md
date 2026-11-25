---
title: "Audit Logs: Rotating the signing key"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/audit-logs.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Audit Logs: Rotating the signing key."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-audit-logs.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-audit-logs-9.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-audit-logs-11.md
---

# Audit Logs

> Source: https://docs.getbifrost.ai/enterprise/audit-logs.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Audit Logs: Rotating the signing key.

## Rotating the signing key

Add the new key to hmac_keys, point active_key_id at it, and keep the old key in the list:

```json theme={null}
{
  "audit_logs": {
    "hmac_keys": [
      { "id": "2025-q4", "key": "env.AUDIT_HMAC_KEY_2025_Q4" },
      { "id": "2026-q1", "key": "env.AUDIT_HMAC_KEY_2026_Q1" }
    ],
    "active_key_id": "2026-q1"
  }
}
```

New rows are signed with 2026-q1. Rows signed with 2025-q4 keep verifying as long as that key stays in the list. Remove a key and its rows can no longer be verified. The verify endpoint then returns valid: false with a reason naming the missing key.

An existing hmac_key keeps working as the key with ID default. To rotate away from it, leave hmac_key set, add the new key to hmac_keys, and set active_key_id to the new key's ID. Don't reuse the ID default in hmac_keys.

Bifrost refuses to start if a key is shorter than 32 bytes, a key ID is invalid, active_key_id names no configured key, or several keys are configured without active_key_id.

Rows signed with the generated key keep verifying after you configure hmac_key or hmac_keys: Bifrost still loads the generated key, under the ID generated, but only to verify. New rows are signed with your configured key.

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
