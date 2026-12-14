---
title: "Audit Logs: System events"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/audit-logs.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Audit Logs: System events."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-audit-logs.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-audit-logs-3.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-audit-logs-5.md
---

# Audit Logs

> Source: https://docs.getbifrost.ai/enterprise/audit-logs.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Audit Logs: System events.

## System events

Background jobs write events too. Their initiator has type system and ID system:<job>. When a user queued the job, onBehalfOfId names that user.

| Event | When |
| - | - |
| directory.synced | A directory or SCIM sync job finishes. |
| identity.reconciled | An identity reconcile job runs. |
| access_profile.propagated | An access profile propagation job finishes. |
| role.profile_applied | A job applies an access profile to every user with a role. |
| role.profile_revoked | A job removes an access profile from every user with a role. |
| access_profile.vk_rotated | Scheduled virtual key rotation runs. The outcome is failure if any key failed to rotate. |
| user.role_synced | A role is synced from the identity provider. Severity high. |
| user.status_reconciled | Status reconcile deprovisions a user. Severity high. |
| audit.retention_purged | Retention deletes old audit rows. |
| config.file_applied | At startup, config.json sections for client config, providers or MCP clients overwrite the stored config. |
| audit.settings_changed | The audit_logs settings differ from the previous boot. Severity high. |
| audit.logging_disabled | The first boot with audit logging turned off. Written once. Severity high. |

At every boot Bifrost compares the audit_logs settings with those of the previous boot. If they differ, it records audit.settings_changed with the diff. Signing keys appear only as key IDs and a short fingerprint of hmac_key, never the key itself. Audit settings are read at startup, so turning logging off takes effect on the next boot. That first boot with disabled: true writes audit.logging_disabled straight to the store and records nothing after it. Someone who turns audit logging off to hide their tracks still leaves that event as the last row.

## Event reference

Every event Bifrost records by name, grouped by area. Events marked "System event" are written by Bifrost itself, with initiator system:<job>; the rest are written when someone calls the management API. Requests that have no named event get a name derived from the route, as described in Event names and diffs, and are not listed here.

## Sign-in and sessions

| Event | What it means and when it occurs |
| - | - |
| auth.login | A user signs in with a password or completes an SSO callback. Failed sign-ins are recorded too, with outcome failure. |
| auth.logout | A user signs out of the dashboard or ends an SSO session. |
| auth.session_refreshed | The dashboard refreshes an SSO session token. |
| auth.setup_session_started | The setup token is exchanged for a setup session while a new install is locked for setup. |
| auth.agent_token_issued | An edge agent exchanges its enrollment credentials for an access token. |
| auth.agent_token_refreshed | An edge agent refreshes its access token. |
| auth.agent_logout | An edge agent signs out and gives up its token. |

## Virtual keys

| Event | What it means and when it occurs |
| - | - |
| virtual_key.created | A virtual key is created, either directly or for a user through their access profile. |
| virtual_key.updated | A virtual key's settings change: budgets, rate limits, allowed models, providers or keys. |
| virtual_key.deleted | A virtual key is deleted. |
| virtual_key.rotated | A virtual key's value is replaced with a new one. Neither key value is stored. |
| virtual_key.user_attached | One or more users are given access to a virtual key. |
| virtual_key.user_detached | A user's access to a virtual key is removed. |
| virtual_key.budget_override_updated | A temporary budget override is set on a virtual key. |
| virtual_key.budget_override_removed | A virtual key's budget override is cleared. |
| virtual_key.secret_revealed | Someone reveals a virtual key's value in the dashboard. |
| virtual_key.secret_copied | Someone copies a virtual key's value from the dashboard. |
