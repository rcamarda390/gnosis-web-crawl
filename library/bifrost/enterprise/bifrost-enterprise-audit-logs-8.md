---
title: "Audit Logs: MCP (cont. 1)"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/audit-logs.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Audit Logs: MCP (cont. 1)."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-audit-logs.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-audit-logs-7.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-audit-logs-9.md
---

# Audit Logs

> Source: https://docs.getbifrost.ai/enterprise/audit-logs.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Audit Logs: MCP (cont. 1).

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
