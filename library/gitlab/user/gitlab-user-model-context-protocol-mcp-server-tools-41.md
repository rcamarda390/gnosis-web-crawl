---
title: "GitLab MCP server tools: search_labels"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab MCP server tools: search_labels."
relates_to:
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools.md
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools-40.md
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools-42.md
---

# GitLab MCP server tools

> Source: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab MCP server tools: search_labels.

## search_labels

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/218121) in GitLab 18.9.
- [Changed](https://gitlab.com/gitlab-org/gitlab/-/work_items/621662) in GitLab 19.5 to accept multiple search terms.
- [Changed](https://gitlab.com/gitlab-org/gitlab/-/work_items/602739) in GitLab 19.6 to accept project_id and group_id.

This tool is part of the [core](by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server.md) toolset.

Searches for labels in a GitLab project or group.

| Parameter    | Type                        | Required | Description |
|--------------|-----------------------------|----------|-------------|
| project_id | string                      | No       | ID or path of the project. Alternative to group_id or full_path. |
| group_id   | string                      | No       | ID or path of the group. Alternative to project_id or full_path. |
| full_path  | string                      | No       | Full path of the project or group (for example, group/project). Alternative to project_id or group_id. Requires is_project. |
| is_project | boolean                     | No       | Whether full_path is a project (true) or group (false). Required with full_path. |
| search     | string or array of strings  | No       | One term or an array of up to 10 terms to filter labels by title. If omitted, lists labels instead. An empty array is invalid. |

Provide exactly one of project_id, group_id, or full_path.

When you search group labels, the results include labels from ancestor and descendant groups.
Results from multiple terms form one list without duplicate labels.

Example:

```plaintext
Show me all labels in project gitlab-org/gitlab
```

## list_wiki_pages

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/240973) in GitLab 19.3.

This tool is part of the [wikis](by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server.md) toolset.

Lists the wiki pages in a GitLab project or group.

| Parameter    | Type    | Required | Description |
|--------------|---------|----------|-------------|
| project_id | string  | No       | Full path or numeric ID of the project (for example, gitlab-org/gitlab or 278964). |
| group_id   | string  | No       | Full path or numeric ID of the group (for example, gitlab-org or 9970). |
| first      | integer | No       | Number of wiki pages to return for forward pagination (maximum 100). |
| after      | string  | No       | Cursor for forward pagination. |

Provide only one project_id or group_id.
Each call returns a single page of results.
If more pages exist, the response includes an end_cursor you can pass as after to fetch the next page.

Example:

```plaintext
List the wiki pages in gitlab-org/gitlab
```
