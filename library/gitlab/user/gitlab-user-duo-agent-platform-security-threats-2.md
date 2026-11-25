---
title: "Security threats in agentic systems: The lethal trifecta (cont. 1)"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/duo_agent_platform/security_threats
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Security threats in agentic systems: The lethal trifecta (cont. 1)."
relates_to:
  - by-subject/gitlab/user/gitlab-user-duo-agent-platform-security-threats.md
  - by-subject/gitlab/user/gitlab-user-duo-agent-platform-security-threats-3.md
---

# Security threats in agentic systems

> Source: https://docs.gitlab.com/user/duo_agent_platform/security_threats · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Security threats in agentic systems: The lethal trifecta (cont. 1).

## The lethal trifecta (cont. 1)

| Trifecta element | [Remote flows (GitLab CI)](https://docs.gitlab.com/user/duo_agent_platform/flows/execution/_index.md#configure-cicd-execution) | Chat [agents](by-subject/gitlab/user/gitlab-user-duo-agent-platform-agents.md) (GitLab UI) | Chat agents and flows (IDE local environment) |
|---|---|---|---|
| Access to private data | Same access as the user who started the flow session, scoped to a top-level group | Same access to GitLab resources as the user who started the flow session, including public resources from groups or projects the user is not a member of | Same access as Chat agents on the GitLab UI, plus access to the local working directory |
| External communication | When the [sandbox](https://docs.gitlab.com/user/duo_agent_platform/environment_sandbox.md#when-the-sandbox-is-applied) (srt) is applied, external communication is limited to allowed domains. GitLab API writes are scoped to the top-level group | Writes to GitLab API only (public and private projects) | Unrestricted network access by default. When turned on, the [local sandbox](https://docs.gitlab.com/editor_extensions/local_sandbox.md) restricts network access for agent actions and local MCP servers. Writes to GitLab API (public and private projects) |
| Exposure to untrusted data | On multi-tenant GitLab instances: access to public resources outside the top-level group hierarchy | On multi-tenant GitLab instances: access to public resources outside the top-level group hierarchy | Unrestricted network access by default. When turned on, the [local sandbox](https://docs.gitlab.com/editor_extensions/local_sandbox.md) restricts network access for agent actions and local MCP servers. On multi-tenant GitLab instances: access to public resources outside the top-level group hierarchy |

## The lethal trifecta (cont. 2)

| Trifecta element | [Remote flows (GitLab CI)](https://docs.gitlab.com/user/duo_agent_platform/flows/execution/_index.md#configure-cicd-execution) | Chat [agents](by-subject/gitlab/user/gitlab-user-duo-agent-platform-agents.md) (GitLab UI) | Chat agents and flows (IDE local environment) |
|---|---|---|---|
| Risk profile | When the sandbox is applied, sandboxing, scope restrictions, and tool limitations break the lethal trifecta. Without the sandbox, the full trifecta can be present | Without strict tool restrictions, the full trifecta is present. Security relies primarily on human approval | Without strict tool restrictions, the full trifecta is present. Security relies primarily on human approval |

## Content protection layers

GitLab Duo Agent Platform executes in the following modes:

- Flows that execute in GitLab Runner jobs, isolated by the sandbox when it is applied.
- IDE and CLI agents that execute on your computer through editor extensions or GitLab CLI.
- GitLab Duo Agentic Chat in the GitLab UI.

The following table describes the security controls and how they apply to each mode:

| Security control | Flows | IDE and CLI agents | GitLab Duo Agentic Chat |
|------------------|--------------|---------------|------------------|
| Sandbox | Isolated VM and sandbox[^sandbox] | Optional [local sandbox](https://docs.gitlab.com/editor_extensions/local_sandbox.md) | Not applied |
| Network egress controls | Configurable allowlist and denylist[^sandbox] | Configurable allowlist and denylist for agent actions and local MCP servers, when the local sandbox is turned on | Not applied |
| Identity | [Composite identity](by-subject/gitlab/user/gitlab-user-duo-agent-platform-composite-identity.md) of a service account and human user | Human user | Human user |
| Human-in-the-loop | Not applied | User approves write API tool calls and terminal commands | User approves write API tool calls |
| Tool restrictions | In each flow definition | In each flow definition | In each flow definition |
| File access restrictions | Sandbox paths, project denylists, and Git-tracked files | Project denylists and Git-tracked files | Project denylists |
| Tool response sanitization | Executed on the server | Executed on the server | Executed on the server |
| Prompt injection detection | Executed on the server through HiddenLayer | Executed on the server through HiddenLayer | Executed on the server through HiddenLayer |
| Secret scanning | Client-side Gitleaks redaction | Client-side Gitleaks redaction | Not applied |

[^sandbox]: Applies only when the [sandbox is applied](https://docs.gitlab.com/user/duo_agent_platform/environment_sandbox.md#when-the-sandbox-is-applied).
