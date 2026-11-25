---
title: "Audit Logs: MCP (cont. 1)"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/audit-logs.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Audit Logs: MCP (cont. 1)."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-audit-logs.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-audit-logs-7.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-audit-logs-9.md
---

# Audit Logs

> Source: https://docs.getbifrost.ai/enterprise/audit-logs.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Audit Logs: MCP (cont. 1).

## MCP (cont. 1)

| Event | What it means and when it occurs |
| - | - |
| mcp_session.reauth_started | A user starts signing in again to an MCP server. |
| mcp_header_credential.submitted | A user submits their own header credentials for an MCP server. |
| mcp_header_credential.revoked | A user's MCP header credentials are revoked. |
| oauth_config.token_revoked | An OAuth configuration and its token are revoked. |

## Guardrails

| Event | What it means and when it occurs |
| - | - |
| guardrail_rule.created | A guardrail rule is created. |
| guardrail_rule.updated | A guardrail rule changes. |
| guardrail_rule.deleted | A guardrail rule is deleted. |
| guardrail_rule.enabled | A disabled guardrail rule is turned on. |
| guardrail_rule.disabled | A guardrail rule is turned off. |
| guardrail_config.created | A guardrail provider configuration is added. |
| guardrail_config.updated | A guardrail provider configuration changes. |
| guardrail_config.deleted | A guardrail provider configuration is removed. |

## Prompts

| Event | What it means and when it occurs |
| - | - |
| prompt.created | A prompt is created. |
| prompt.updated | A prompt's name or folder changes. |
| prompt.deleted | A prompt is deleted. |
| prompt_folder.created | A prompt folder is created. |
| prompt_folder.updated | A prompt folder is renamed or changed. |
| prompt_folder.deleted | A prompt folder is deleted. |
| prompt_version.created | A new version of a prompt is saved. |
| prompt_version.deleted | A prompt version is deleted. |
| prompt_session.created | A prompt playground session is started. |
| prompt_session.updated | A playground session's messages or settings change. |
| prompt_session.renamed | A playground session is renamed. |
| prompt_session.committed | A playground session is saved as a new prompt version. |
| prompt_session.deleted | A playground session is deleted. |
| prompt_deployment.created | A prompt version is deployed. |
| prompt_deployment.updated | A prompt deployment changes, such as the version it serves. |
| prompt_deployment.deleted | A prompt deployment is removed. |

## Skills and agents

| Event | What it means and when it occurs |
| - | - |
| skill.created | A skill is created. |
| skill.updated | A skill's content or settings change. |
| skill.deleted | A skill is deleted. |
| skill.version_shifted | A skill is moved to a given version. |
| skills_version.bumped | The shared version number of all skills is bumped. |
| skill_file.uploaded | A file is uploaded to a skill. |
| skill_file.orphans_deleted | Uploaded skill files that no skill references are cleaned up. |
| agent.created | An agent is registered with the agent gateway. |
| agent.updated | An agent's settings change. |
| agent.deleted | An agent is removed. |
| agent_push_config.deleted | A push notification config for an agent task is removed. |
| agent_logs.deleted | Agent gateway history is deleted. |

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
