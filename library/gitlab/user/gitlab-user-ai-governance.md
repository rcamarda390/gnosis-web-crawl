---
title: "AI Governance"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/ai-governance
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use AI Governance."
relates_to:
---

# AI Governance

> Source: https://docs.gitlab.com/user/ai-governance · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AI Governance.

- Tier: Premium, Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

The AI Governance features help security and compliance teams
monitor, audit, and control AI agent activity across an organization.

These features apply to both GitLab Duo Agent Platform agents and external agents
such as Claude Code and Cursor that connect through the GitLab MCP server.

## Features

| Feature | Description |
|:--------|:------------|
| [AI Governance Dashboard](https://docs.gitlab.com/user/governance-dashboard.md) | Monitor AI agent sessions, audit logs, and developer exposure across a group. |
| [AI audit events](https://docs.gitlab.com/user/ai-audit-events.md) | Browse and filter a unified record of agent activity for compliance and governance purposes, including tool calls to the GitLab MCP server. |
| [Tool governance](https://docs.gitlab.com/user/tool-governance.md) | Configure Allow, Ask, and Deny policies for agent tools, enforced at execution time for all connecting clients. |
| [Connect Externally Connected Agents (ECAs)](https://docs.gitlab.com/user/externally-connected-agents.md) | Record Claude Code, Cursor, and Codex sessions with the GitLab CLI so they appear on the dashboard as ECAs. |

Each feature has different tier and availability requirements. Check the individual feature page for details.

## Related topics

- [GitLab Duo Agent Platform](by-subject/gitlab/user/gitlab-user-duo-agent-platform.md)
- [Compliance features](by-subject/gitlab/user/gitlab-user-compliance.md)
- [Audit events](https://docs.gitlab.com/compliance/audit_events.md)
