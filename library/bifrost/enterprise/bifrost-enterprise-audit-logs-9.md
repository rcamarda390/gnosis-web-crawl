---
title: "Audit Logs: Edge"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/audit-logs.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Audit Logs: Edge."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-audit-logs.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-audit-logs-8.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-audit-logs-10.md
---

# Audit Logs

> Source: https://docs.getbifrost.ai/enterprise/audit-logs.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Audit Logs: Edge.

## Edge

| Event | What it means and when it occurs |
| - | - |
| device.deleted | An enrolled device is removed. |
| edge_config.updated | Edge settings change. Severity high when the legacy CA key cutoff changes. |
| edge_config.domain_added | A domain is added to the Edge domain list. |
| edge_config.domain_removed | A domain is removed from the Edge domain list. |
| edge_config.interception_updated | The interception kill switch is turned on or off, or its scope changes. |
| edge_config.virtual_key_auth_updated | Virtual key authentication for Edge traffic is turned on or off. |
| edge_ca.generated | A new Edge CA certificate is generated. |
| edge_ca.imported | An existing CA certificate is imported for Edge. |
| edge_ca.rotated | The Edge CA certificate is rotated. |
| network_trust.added | A network range is added to the trusted networks list. Severity high. |
| network_trust.removed | A network range is removed from the trusted networks list. Severity high. |
| app.approval_updated | An app is approved or blocked for Edge devices, one at a time or in a batch. Severity high. |
| mcp_server.approval_updated | An MCP server is approved or blocked for Edge devices, one at a time or in a batch. |
| edge_app_setting.updated | A user changes one of their own Edge app settings, such as a default model. |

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
