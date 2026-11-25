---
title: "Audit Logs: Logs, alerts and webhooks"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/audit-logs.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Audit Logs: Logs, alerts and webhooks."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-audit-logs.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-audit-logs-8.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-audit-logs-10.md
---

# Audit Logs

> Source: https://docs.getbifrost.ai/enterprise/audit-logs.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Audit Logs: Logs, alerts and webhooks.

## Logs, alerts and webhooks

| Event | What it means and when it occurs |
| - | - |
| logs.deleted | Request logs are deleted. |
| mcp_logs.deleted | MCP tool call logs are deleted. |
| logs.cost_recalculation_started | An admin starts recalculating the cost of stored logs. |
| logs.cost_recalculation_cancelled | A running cost recalculation is cancelled. |
| user_agent_mapping.created | A rule that maps a user agent to an app name in the logs is created. |
| user_agent_mapping.updated | A user agent mapping changes. |
| user_agent_mapping.deleted | A user agent mapping is deleted. |
| alert_channel.created | An alert channel, such as Slack or a webhook, is added. |
| alert_channel.updated | An alert channel changes. |
| alert_channel.deleted | An alert channel is removed. |
| alert_rule.created | An alert rule is created. |
| alert_rule.updated | An alert rule changes. |
| alert_rule.deleted | An alert rule is deleted. |
| webhook.created | A webhook endpoint is added. |
| webhook.updated | A webhook endpoint changes. |
| webhook.deleted | A webhook endpoint is removed. |
| webhook.secret_rotated | A webhook endpoint's signing secret is replaced. |
| webhook.redelivered | A past webhook delivery is sent again. |
| warp_config.updated | Warp settings change. |
| warp_backfill.started | A Warp backfill over existing logs is started. |
| warp_backfill.cancelled | A running Warp backfill is cancelled. |
| notification.published | An admin publishes a notification to dashboard users. |

## Configuration and platform

| Event | What it means and when it occurs |
| - | - |
| config.updated | The gateway's client configuration changes through /api/config. |
| config_metadata.updated | Dashboard preferences stored with the config change, such as onboarding state. |
| config.file_applied | System event. At startup, a config.json section overwrites the stored config. |
| proxy_config.updated | Outbound proxy settings change. |
| large_payload_config.updated | Settings for handling large request payloads change. |
| feature_flag.updated | A feature flag is turned on or off. |
| plugin.created | A plugin is added. |
| plugin.updated | A plugin's configuration changes or it is turned on or off. |
| plugin.deleted | A plugin is removed. |
| cache.cleared | Cached responses are cleared, all at once or for one key. |
| vault.cache_flushed | Secrets cached from the vault are flushed, so they are read again. |
| branding.updated | Custom branding, such as the logo or colors, changes. |
| branding.reset | Custom branding goes back to the default. |
| license.uploaded | A new license is uploaded. Severity high. |
| cluster.ghost_nodes_removed | Nodes that stopped responding are removed from the cluster member list. |
| sidekiq_job.cancelled | A background job is cancelled. |

## Audit logging

| Event | What it means and when it occurs |
| - | - |
| audit.settings_changed | System event. The audit_logs settings differ from the previous boot. Severity high. |
| audit.logging_disabled | System event. Bifrost boots with audit logging turned off. Written once, on the first such boot. Severity high. |
| audit.retention_purged | System event. Retention deletes audit rows older than the retention period. |

## Signing keys

Bifrost signs every audit row with HMAC-SHA256. New rows use the v2 format, v2:<key id>:<hex>, and the signature covers every field except tags, attachments and reason (handlers may set these after insert), the request IP and initiator host (omit_ip_addresses blanks these), and created_at. Rows written before v2 keep their v1 signatures and still verify.

GET /api/governance/audit-logs/{id}/verify returns valid, the algorithm (hmac-sha256-v1 or hmac-sha256-v2), the key_id, and a reason when the check fails. It no longer returns the computed and stored signatures, since a reader holding the expected HMAC could forge a matching row.

If you configure no key, Bifrost generates one, encrypts it, and stores it in the config store under the ID generated. Every node uses that key and it survives restarts. Earlier versions generated a random key per node on every boot, so signatures from before a restart never verified.
