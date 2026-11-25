---
title: "GitLab MCP server tools: list_groups"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab MCP server tools: list_groups."
relates_to:
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools.md
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools-39.md
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools-41.md
---

# GitLab MCP server tools

> Source: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab MCP server tools: list_groups.

## list_groups

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/work_items/607719) in GitLab 19.4.

This tool is part of the [core](by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server.md) toolset.

Lists groups, for navigating the group hierarchy and discovering group IDs and full
paths to use with other tools. Without group_id, this tool lists top-level groups
where you are a member. With group_id, it lists the direct subgroups of that group,
regardless of membership. Set include_subgroups to true to recurse into all
descendant subgroups. With no group_id, that lists your groups at any depth.
Archived groups and groups pending deletion are excluded.

| Parameter           | Type    | Required | Description |
|---------------------|---------|----------|-------------|
| group_id         | string  | No       | ID or full path of a parent group to list subgroups of. Omit to list top-level groups where you are a member. |
| search            | string  | No       | Search groups by name or full path. |
| visibility        | string  | No       | Filter by visibility level: public, internal, or private. |
| include_subgroups | boolean | No       | Include all descendant subgroups recursively instead of direct children only. |
| after             | string  | No       | Cursor for forward pagination. |
| first             | integer | No       | Number of groups to return for forward pagination. Default is 20, maximum is 100. |

Example:

```plaintext
List the subgroups of gitlab-org
```

## search

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/566143) in GitLab 18.4.
- Searching groups and projects and ordering and sorting results [added](https://gitlab.com/gitlab-org/gitlab/-/issues/571132) in GitLab 18.6.
- [Renamed](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/214734) from gitlab_search to search in GitLab 18.8.

This tool is part of the [core](by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server.md) toolset.

Searches for a term across the entire GitLab instance with the search API.
This tool is available for global, group, and project search.
Available scopes depend on the [search type](by-subject/gitlab/user/gitlab-user-search.md).

| Parameter      | Type             | Required | Description |
|----------------|------------------|----------|-------------|
| scope        | string           | Yes      | Search scope (for example, work_items, merge_requests, or projects). |
| search       | string           | Yes      | Search term. |
| group_id     | string           | No       | ID or full path of the group you want to search. |
| project_id   | string           | No       | ID or full path of the project you want to search. |
| state        | string           | No       | State of search results (for work_items and merge_requests). |
| confidential | boolean          | No       | Filters results by confidentiality (for work_items). Default is false. |
| fields       | array of strings | No       | Array of fields you want to search (for work_items and merge_requests). |
| order_by     | string           | No       | Attribute to order results by. Default is created_at for basic search and relevance for advanced search. |
| sort         | string           | No       | Sort direction for results. Default is desc. |
| per_page     | integer          | No       | Number of results per page. Default is 20. |
| page         | integer          | No       | Current page number. Default is 1. |

Example:

```plaintext
Search issues for "flaky test" across GitLab
```
