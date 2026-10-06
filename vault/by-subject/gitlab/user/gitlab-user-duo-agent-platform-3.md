---
title: "GitLab Duo Agent Platform: Generally available features (cont. 3)"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/duo_agent_platform
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use GitLab Duo Agent Platform: Generally available features (cont. 3)."
relates_to: ["gitlab-user-duo-agent-platform", "gitlab-user-duo-agent-platform-2"]
---

# GitLab Duo Agent Platform

> Source: https://docs.gitlab.com/user/duo_agent_platform · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use GitLab Duo Agent Platform: Generally available features (cont. 3).

## Generally available features (cont. 3)

| Feature | Free | Premium | Ultimate |
|---------|---------|---------|---------|
| [Secret False Positive Detection Flow](flows/foundational_flows/secret_false_positive_detection.md) <br /> Automatically identify and filter false positives in secret detection findings. | {{< no >}} | {{< no >}}  | {{< yes >}} |
| [Permissions Assistant](agents/foundational_agents/permissions_assistant.md) <br /> Select the right permissions when creating a fine-grained personal access token. | {{< no >}} | {{< no >}}  | {{< yes >}} |
| [Security Analyst Agent](agents/foundational_agents/security_analyst_agent.md) <br /> Automate repetitive security tasks: Triage issues, analyze vulnerabilities, and generate fixes. | {{< no >}} | {{< no >}}  | {{< yes >}} |

[^mcp-clients-consume]: MCP clients do not consume credits directly. However, any Agent Platform usage, such as model requests made through an MCP client, might consume credits.

## Beta and experimental features that consume credits

These features are either beta or experimental and consume GitLab Credits.

| Feature | Free | Premium | Ultimate |
|---------|---|---|---|
| [GitLab for Slack app](../project/integrations/gitlab_slack_application.md#gitlab-duo) <br /> Interact with GitLab Duo from Slack. | {{< no >}} | {{< yes >}} | {{< yes >}} |
| [Security Review Flow](flows/foundational_flows/security_review.md) <br /> Detects business logic vulnerabilities in merge requests. | {{< no >}} | {{< no >}} | {{< yes >}} |

## Beta and experimental features that don't consume credits

These features are either beta or experimental and do not consume GitLab Credits.

For [users on the Free](../../subscriptions/gitlab_credits.md#for-the-free-tier) tier, these beta and experimental features do not consume credits,
but you require credits in your monthly commitment pool to access them.

> [!warning]
> When a feature becomes generally available, usage of the feature starts to consume GitLab Credits on all GitLab versions and on all offerings.
> Beta features that don't consume credits can change to generally available with usage billing at any time.

## Beta and experimental features that don't consume credits (cont. 1)

| Feature | Free | Premium | Ultimate |
|---------|---|---|---|
| [Agent tool governance](../ai-governance/tool-governance.md) <br /> Configure tool-level approval policies to gate sensitive agent actions with human approval at execution time. | {{< yes >}} | {{< yes >}} | {{< yes >}} |
| [AI audit event report](../ai-governance/ai-audit-events.md) <br /> Browse and filter a unified record of GitLab Duo agent activity for compliance and governance purposes. | {{< no >}} | {{< yes >}} | {{< yes >}} |
| [AI Governance Dashboard](../ai-governance/governance-dashboard.md) <br /> Monitor AI agent sessions, audit logs, and developer exposure across a group. | {{< no >}} | {{< no >}} | {{< yes >}} |
| [CI Expert Agent](agents/foundational_agents/ci_expert_agent.md) <br /> Create, debug, and optimize GitLab CI/CD pipelines. | {{< yes >}} | {{< yes >}} | {{< yes >}} |
| [External MCP servers](../gitlab_duo/model_context_protocol/ai_catalog_mcp_servers.md) <br /> Connect custom agents to external data sources and third-party services using MCP servers. | {{< no >}} | {{< yes >}} | {{< yes >}} |
| [Agentic Breaking Change Resolution Flow](flows/foundational_flows/agentic-breaking-change-resolution.md) <br /> Analyze pipeline failures on dependency bump merge requests and create code fixes to resolve breaking changes introduced by the dependency update. | {{< no >}} | {{< no >}} | {{< yes >}} |
| [Support Assistant](agents/foundational_agents/support_assistant.md) <br /> Diagnose and resolve GitLab product problems. | {{< no >}} | {{< yes >}} | {{< yes >}} |
| [Recommend Reviewers Flow](../project/merge_requests/reviews/automatic_reviewer_assignment.md#recommend-reviewers-with-the-recommend-reviewers-flow) <br /> Recommend the reviewers best suited to review a merge request. | {{< no >}} | {{< yes >}} | {{< yes >}} |
