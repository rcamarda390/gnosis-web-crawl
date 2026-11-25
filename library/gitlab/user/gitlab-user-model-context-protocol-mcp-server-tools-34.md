---
title: "GitLab MCP server tools: list_vulnerabilities"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab MCP server tools: list_vulnerabilities."
relates_to:
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools.md
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools-33.md
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools-35.md
---

# GitLab MCP server tools

> Source: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab MCP server tools: list_vulnerabilities.

## list_vulnerabilities

- Tier: Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/251243) in GitLab 19.4.

This tool is part of the [code_security](by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server.md) toolset.

Lists security vulnerabilities in a GitLab project, with optional filters and cursor pagination.
Returns paginated vulnerability metadata. To get full details for a single vulnerability,
use get_vulnerability.

Requires the security dashboard feature to be enabled.

This tool is listed only when the licensed feature is available for you.
For more information, see [select tool groups](by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server.md).

| Parameter            | Type             | Required | Description |
|----------------------|------------------|----------|-------------|
| project_full_path  | string           | Yes      | Full path of the project (for example, namespace/project or group/subgroup/project). |
| severity           | array of strings | No       | Filter by severity level. Omit to include vulnerabilities of any severity. One or more of CRITICAL, HIGH, MEDIUM, LOW, INFO, or UNKNOWN. |
| report_type        | array of strings | No       | Filter by security report type. Omit to include all report types. For example, SAST, DAST, or DEPENDENCY_SCANNING. |
| state              | array of strings | No       | Filter by vulnerability state. Omit to include vulnerabilities in any state. One or more of CONFIRMED, DETECTED, DISMISSED, or RESOLVED. |
| first              | integer          | No       | Number of vulnerabilities to return for forward pagination. Default is 20, maximum is 100. |
| after              | string           | No       | Cursor for forward pagination. Use pageInfo.endCursor from a previous response. |

Example:

```plaintext
List critical and high severity vulnerabilities in project gitlab-org/gitlab
```

## get_vulnerability

- Tier: Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/251243) in GitLab 19.4.
- Output fields dismissalReason, stateComment, confirmedBy, and dismissedBy [added](https://gitlab.com/gitlab-org/gitlab/-/work_items/640194) in GitLab 19.7.

This tool is part of the [code_security](by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server.md) toolset.

Returns comprehensive details for a single vulnerability, including title, state, description,
severity, identifiers, and the context behind its state (dismissal reason, state comment,
and the users who confirmed or dismissed it).

This tool is listed only when the licensed feature is available for you.
For more information, see [select tool groups](by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server.md).

With a [fine-grained personal access token](https://docs.gitlab.com/auth/tokens/fine_grained_access_tokens.md),
these nested objects need their own permission:

- project: the [Project resource and the Read permission](https://docs.gitlab.com/auth/tokens/fine_grained_access_tokens_rest.md#project).
- confirmedBy and dismissedBy: the [User resource and the Read permission](https://docs.gitlab.com/auth/tokens/fine_grained_access_tokens_rest.md#user).

Without these permissions, the tool still succeeds but returns null for those fields.

| Parameter          | Type   | Required | Description |
|--------------------|--------|----------|-------------|
| vulnerability_id | string | Yes      | Numeric ID of the vulnerability (for example, 567). |

Example:

```plaintext
Get full details for vulnerability 567
```
