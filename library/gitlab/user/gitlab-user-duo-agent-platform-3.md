---
title: "GitLab Duo Agent Platform: Generally available features (cont. 3)"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/duo_agent_platform
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab Duo Agent Platform: Generally available features (cont. 3)."
relates_to:
  - by-subject/gitlab/user/gitlab-user-duo-agent-platform.md
  - by-subject/gitlab/user/gitlab-user-duo-agent-platform-2.md
---

# GitLab Duo Agent Platform

> Source: https://docs.gitlab.com/user/duo_agent_platform · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab Duo Agent Platform: Generally available features (cont. 3).

## Generally available features (cont. 3)

| Feature | Free | Premium | Ultimate |
|---------|---------|---------|---------|
| [Secret False Positive Detection Flow](https://docs.gitlab.com/user/flows/foundational_flows/secret_false_positive_detection.md) <br /> Automatically identify and filter false positives in secret detection findings. | No | No | Yes |
| [Permissions Assistant](https://docs.gitlab.com/auth/tokens/permissions_assistant.md) <br /> Select the right permissions when creating a fine-grained personal access token. | No | No | Yes |
| [Security Analyst Agent](by-subject/gitlab/user/gitlab-user-application-security-security-analyst-agent.md) <br /> Automate repetitive security tasks: Triage issues, analyze vulnerabilities, and generate fixes. | No | No | Yes |
| [MCP server](by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server.md) <br /> Securely connect AI tools and applications to your GitLab instance. | Yes | Yes | Yes |

[^mcp-clients-consume]: MCP clients do not consume credits directly. However, any Agent Platform usage, such as model requests made through an MCP client, might consume credits.

## Beta and experimental features that consume credits

These features are either beta or experimental and consume GitLab Credits.

| Feature | Free | Premium | Ultimate |
|---------|---|---|---|
| [GitLab for Slack app](by-subject/gitlab/user/gitlab-user-project-integrations-gitlab-slack-application.md) <br /> Interact with GitLab Duo from Slack. | No | Yes | Yes |
| [Security Review Flow](https://docs.gitlab.com/application_security/security_review.md) <br /> Detects business logic vulnerabilities in merge requests. | No | No | Yes |
| [Standard reviews by Code Review Flow](https://docs.gitlab.com/user/flows/foundational_flows/code_review/_index.md#review-level) <br /> Thorough, variable-priced reviews for complex changes. | Yes | Yes | Yes |

## Beta and experimental features that don't consume credits

These features are either beta or experimental and do not consume GitLab Credits.

For [users on the Free](https://docs.gitlab.com/subscriptions/gitlab_credits.md#for-the-free-tier) tier, these beta and experimental features do not consume credits,
but you require credits in your monthly commitment pool to access them.

> [!warning]
> When a feature becomes generally available, usage of the feature starts to consume GitLab Credits on all GitLab versions and on all offerings.
> Beta features that don't consume credits can change to generally available with usage billing at any time.

## Beta and experimental features that don't consume credits (cont. 1)

| Feature | Free | Premium | Ultimate |
|---------|---|---|---|
| [Agent tool governance](https://docs.gitlab.com/ai-governance/tool-governance.md) <br /> Configure tool-level approval policies to gate sensitive agent actions with human approval at execution time. | Yes | Yes | Yes |
| [AI audit event report](https://docs.gitlab.com/ai-governance/ai-audit-events.md) <br /> Browse and filter a unified record of GitLab Duo agent activity for compliance and governance purposes. | No | Yes | Yes |
| [AI Governance Dashboard](https://docs.gitlab.com/ai-governance/governance-dashboard.md) <br /> Monitor AI agent sessions, audit logs, and developer exposure across a group. | No | No | Yes |
| [CI Expert Agent](https://docs.gitlab.com/topics/build_your_application/ci_expert_agent.md) <br /> Create, debug, and optimize GitLab CI/CD pipelines. | Yes | Yes | Yes |
| [External MCP servers](https://docs.gitlab.com/gitlab_duo/model_context_protocol/ai_catalog_mcp_servers.md) <br /> Connect custom agents to external data sources and third-party services using MCP servers. | No | Yes | Yes |
| [Generate Workplan Flow](https://docs.gitlab.com/work_items/workplan.md) <br /> Draft a workplan for a work item and add it to the Implementation widget. | No | Yes | Yes |
| [Agentic Breaking Change Resolution Flow](https://docs.gitlab.com/user/flows/foundational_flows/agentic-breaking-change-resolution.md) <br /> Analyze pipeline failures on dependency bump merge requests and create code fixes to resolve breaking changes introduced by the dependency update. | No | No | Yes |
| [Support Assistant](https://docs.gitlab.com/user/agents/foundational_agents/support_assistant.md) <br /> Diagnose and resolve GitLab product problems. | No | Yes | Yes |
