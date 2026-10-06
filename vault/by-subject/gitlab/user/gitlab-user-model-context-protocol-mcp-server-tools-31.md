---
title: "GitLab MCP server tools: `semantic_search` (cont. 1)"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use GitLab MCP server tools: `semantic_search` (cont. 1)."
relates_to: ["gitlab-user-model-context-protocol-mcp-server-tools", "gitlab-user-model-context-protocol-mcp-server-tools-30"]
---

# GitLab MCP server tools

> Source: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use GitLab MCP server tools: `semantic_search` (cont. 1).

## `semantic_search` (cont. 1)

Searches relevant content in a GitLab project by meaning rather than by keyword. Use this tool when you do not know the exact symbol or file
name, or to discover how a behavior is implemented across a codebase.
For more information, including setup and enablement,
see [semantic code search](../gitlab_duo/semantic_code_search.md).

| Parameter        | Type    | Required | Description |
|------------------|---------|----------|-------------|
| `scope`          | string  | Yes      | Type of content to search. Only `code` is supported. |
| `q`              | string  | Yes      | Natural language search query. |
| `project_id`     | string  | Yes      | ID or full path of the project. |
| `directory_path` | string  | No       | Restricts the search to files under this directory path (for example, `app/services/`). Must be a relative path, without a leading slash or `..` segments. Applies only when `scope` is `code`. |
| `knn`            | integer | No       | Number of nearest neighbors retrieved internally. Default is `64`, maximum is `100`. Higher values improve recall at the cost of latency. Applies only when `scope` is `code`. |
| `limit`          | integer | No       | Maximum number of results to return. Default is `20`, maximum is `100`. Applies only when `scope` is `code`. |

Results are grouped by file. Each file includes merged line ranges with content and a
relevance score. For best results, describe the functionality or behavior you're
interested in rather than using generic keywords or specific function or variable names.

Example:

```plaintext
How are authorizations managed in this project?
```

## `attach_scan_profile`

{{< history >}}

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/240685) in GitLab 19.2.

{{< /history >}}

Attaches the given security scan profile to the specified projects, or to all projects under the specified groups.

| Parameter                  | Type             | Required | Description |
|----------------------------|------------------|----------|-------------|
| `security_scan_profile_id` | string           | Yes      | Global ID of the security scan profile (for example, `gid://gitlab/Security::ScanProfile/1`). |
| `project_ids`              | array of strings | No       | Array of global IDs of projects (for example, `[gid://gitlab/Project/1]`). This is required unless `group_ids` is provided. |
| `group_ids`                | array of strings | No       | Array of global IDs of groups (for example, `[gid://gitlab/Group/1]`). This is required unless `project_ids` is provided. |

Example:

```plaintext
Attach `gid://gitlab/Security::ScanProfile/1` to all projects under `gid://gitlab/Group/1`.
```
