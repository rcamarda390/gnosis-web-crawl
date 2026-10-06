---
title: "Security threats in agentic systems: The lethal trifecta (cont. 1)"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/duo_agent_platform/security_threats
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Security threats in agentic systems: The lethal trifecta (cont. 1)."
relates_to: ["gitlab-user-duo-agent-platform-security-threats", "gitlab-user-duo-agent-platform-security-threats-3"]
---

# Security threats in agentic systems

> Source: https://docs.gitlab.com/user/duo_agent_platform/security_threats · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Security threats in agentic systems: The lethal trifecta (cont. 1).

## The lethal trifecta (cont. 1)

| Trifecta element | [Remote flows (GitLab CI)](flows/execution/_index.md#configure-cicd-execution) | Chat [agents](agents/_index.md) (GitLab UI) | Chat agents and flows (IDE local environment) |
|---|---|---|---|
| Access to private data | Same access as the user who started the flow session, scoped to a top-level group | Same access to GitLab resources as the user who started the flow session, including public resources from groups or projects the user is not a member of | Same access as Chat agents on the GitLab UI, plus access to the local working directory |
| External communication | [Sandboxed](environment_sandbox.md) (`srt`) blocks external communication. GitLab API writes are scoped to the top-level group | Writes to GitLab API only (public and private projects) | Unrestricted network access. Writes to GitLab API (public and private projects) |
| Exposure to untrusted data | On multi-tenant GitLab instances: access to public resources outside the top-level group hierarchy | On multi-tenant GitLab instances: access to public resources outside the top-level group hierarchy | Unrestricted network access. On multi-tenant GitLab instances: access to public resources outside the top-level group hierarchy |
| Risk profile | Sandboxing, scope restrictions, and tool limitations break the lethal trifecta | Without strict tool restrictions, the full trifecta is present. Security relies primarily on human approval | Without strict tool restrictions, the full trifecta is present. Security relies primarily on human approval |

## Content protection layers

GitLab Duo Agent Platform executes in the following modes:

- Flows that execute in GitLab Runner jobs with full sandbox isolation.
- IDE and CLI agents that execute on your computer through editor extensions or GitLab CLI.
- GitLab Duo Agentic Chat in the GitLab UI.

The following table describes the security controls and how they apply to each mode:

| Security control | Flows | IDE and CLI agents | GitLab Duo Agentic Chat |
|------------------|--------------|---------------|------------------|
| Sandbox | Isolated VM and sandbox | Not applied | Not applied |
| Network egress controls | Configurable allowlist and denylist | Not applied | Not applied |
| Identity | [Composite identity](composite_identity.md) of a service account and human user | Human user | Human user |
| Human-in-the-loop | Not applied | User approves write API tool calls and terminal commands | User approves write API tool calls |
| Tool restrictions | In each flow definition | In each flow definition | In each flow definition |
| File access restrictions | Sandbox paths, project denylists, and Git-tracked files | Project denylists and Git-tracked files | Project denylists |
| Tool response sanitization | Executed on the server | Executed on the server | Executed on the server |
| Prompt injection detection | Executed on the server through HiddenLayer | Executed on the server through HiddenLayer | Executed on the server through HiddenLayer |
| Secret scanning | Client-side Gitleaks redaction | Client-side Gitleaks redaction | Not applied |
