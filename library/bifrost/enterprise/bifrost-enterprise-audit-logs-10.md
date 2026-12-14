---
title: "Audit Logs: Audit logging"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/audit-logs.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Audit Logs: Audit logging."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-audit-logs.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-audit-logs-9.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-audit-logs-11.md
---

# Audit Logs

> Source: https://docs.getbifrost.ai/enterprise/audit-logs.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Audit Logs: Audit logging.

## Audit logging

| Event | What it means and when it occurs |
| - | - |
| audit.settings_changed | System event. The audit_logs settings differ from the previous boot. Severity high. |
| audit.logging_disabled | System event. Bifrost boots with audit logging turned off. Written once, on the first such boot. Severity high. |
| audit.retention_purged | System event. Retention deletes audit rows older than the retention period. |
| audit.connector_updated | An [audit log connector](by-subject/bifrost/enterprise/bifrost-enterprise-audit-log-connectors-overview.md) is saved: turned on or off, or its settings changed. Secrets are masked in the diff. Severity high. |

## Signing keys

Bifrost signs every audit row with HMAC-SHA256. New rows use the v2 format, v2:<key id>:<hex>, and the signature covers every field except tags, attachments and reason (handlers may set these after insert), the request IP and initiator host (omit_ip_addresses blanks these), and created_at. Rows written before v2 keep their v1 signatures and still verify.

GET /api/governance/audit-logs/{id}/verify returns valid, the algorithm (hmac-sha256-v1 or hmac-sha256-v2), the key_id, and a reason when the check fails. It no longer returns the computed and stored signatures, since a reader holding the expected HMAC could forge a matching row.

If you configure no key, Bifrost generates one, encrypts it, and stores it in the config store under the ID generated. Every node uses that key and it survives restarts. Earlier versions generated a random key per node on every boot, so signatures from before a restart never verified.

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
