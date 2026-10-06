---
title: "GitLab Duo Agent Platform: Generally available features (cont. 1)"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/duo_agent_platform
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use GitLab Duo Agent Platform: Generally available features (cont. 1)."
relates_to: ["gitlab-user-duo-agent-platform", "gitlab-user-duo-agent-platform-3"]
---

# GitLab Duo Agent Platform

> Source: https://docs.gitlab.com/user/duo_agent_platform · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use GitLab Duo Agent Platform: Generally available features (cont. 1).

## Generally available features (cont. 1)

| Feature | Free | Premium | Ultimate |
|---------|---------|---------|---------|
| [Agentic Chat](../gitlab_duo_chat/agentic_chat.md) <br /> Answer complex questions and autonomously create and edit files. | {{< yes >}} | {{< yes >}}  | {{< yes >}} |
| [Code Suggestions](code_suggestions/_index.md) <br /> Get AI-powered suggestions as you write code. | {{< yes >}} | {{< yes >}}  | {{< yes >}} |
| [Custom agents](agents/custom.md) <br /> Build team-specific agents for your unique development requirements. | {{< yes >}} |  {{< yes >}}  | {{< yes >}} |
| [External agents](agents/external.md) <br /> Securely connect third-party integrations and tools to extend Agent Platform capabilities. | {{< no >}} |  {{< yes >}}  | {{< yes >}} |
| [Planner Agent](agents/foundational_agents/planner.md) <br /> Plan, prioritize, and track work. | {{< yes >}} | {{< yes >}}  | {{< yes >}} |
| [Data Analyst Agent](agents/foundational_agents/data_analyst.md) <br /> Analyze data and generate insights from your development metrics and project data. | {{< yes >}} | {{< yes >}}  | {{< yes >}} |
| [Developer Flow](../project/merge_requests/developer.md) <br /> Convert issues into merge requests. | {{< yes >}} | {{< yes >}}  | {{< yes >}} |
| [Code Review Flow](flows/foundational_flows/code_review/_index.md) <br /> Automate code review tasks and enforce coding standards across your team. | {{< yes >}} | {{< yes >}}  | {{< yes >}} |
| [Convert to GitLab CI/CD Flow](flows/foundational_flows/convert_to_gitlab_ci.md) <br /> Convert legacy CI/CD pipelines to the GitLab CI/CD format. | {{< yes >}} | {{< yes >}}  | {{< yes >}} |
| [Fix CI/CD Pipeline Flow](flows/foundational_flows/fix_pipeline.md) <br /> Diagnose and automatically fix failing CI/CD pipelines. | {{< yes >}} | {{< yes >}}  | {{< yes >}} |
| [Software Development Flow](flows/foundational_flows/software_development.md) <br /> Create a full, multi-step plan before executing it. | {{< yes >}} | {{< yes >}}  | {{< yes >}} |

## Generally available features (cont. 2)

| Feature | Free | Premium | Ultimate |
|---------|---------|---------|---------|
| [MCP clients](../gitlab_duo/model_context_protocol/mcp_clients.md) <br /> Access GitLab resources and tools from any MCP-compatible AI client or IDE extension.[^mcp-clients-consume] | {{< yes >}} | {{< yes >}} | {{< yes >}} |
| [Custom flows](flows/custom.md) <br /> Combine multiple agents to solve your business problems. | {{< yes >}} | {{< yes >}} | {{< yes >}} |
| [Interactions in merge requests](../project/merge_requests/duo_in_merge_requests.md#interact-with-gitlab-duo) <br /> Ask questions and discuss feedback in merge request comment threads. | {{< yes >}} | {{< yes >}} | {{< yes >}} |
| [Resolve merge conflicts](../project/merge_requests/conflicts.md#resolve-conflicts-with-gitlab-duo) <br /> Autonomously analyze merge conflicts, edit conflicting files, and push a resolution commit. | {{< no >}} | {{< yes >}} | {{< yes >}} |
| [Flow Creator Agent](agents/foundational_agents/flow_creator.md) <br /> Create custom flows for the AI Catalog. | {{< no >}} | {{< yes >}}  | {{< yes >}} |
| [Resolve review discussions](../project/merge_requests/duo_in_merge_requests.md#resolve-a-discussion-with-gitlab-duo) <br /> Autonomously analyze a review discussion, push the requested changes, and resolve the thread. | {{< no >}} | {{< yes >}} | {{< yes >}} |
| [SAST False Positive Detection Flow](../application_security/vulnerabilities/false_positive_detection.md) <br /> Automatically identify and filter out false positives in SAST security scans. | {{< no >}} | {{< no >}}  | {{< yes >}} |
| [SAST Vulnerability Resolution Flow](flows/foundational_flows/agentic_sast_vulnerability_resolution.md) <br /> Automatically generate fixes and remediation steps for SAST vulnerabilities. | {{< no >}} | {{< no >}}  | {{< yes >}} |
