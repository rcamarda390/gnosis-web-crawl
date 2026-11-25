---
title: "GitLab MCP server tools: get_work_item_types"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab MCP server tools: get_work_item_types."
relates_to:
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools.md
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools-38.md
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools-40.md
---

# GitLab MCP server tools

> Source: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab MCP server tools: get_work_item_types.

## get_work_item_types

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/237071) in GitLab 19.1.

This tool is part of the [work_items](by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server.md) toolset.

Lists the work item types available in a namespace (group or project), including
system-defined types (such as Issue, Epic, and Task) and custom types.
Each returned type includes its global ID, name, icon, and the widget types enabled on it,
so you can avoid setting fields the type does not support.

For project-level types, get_project with include: ["work_item_types"] returns the same data
alongside the project.

| Parameter    | Type   | Required | Description |
|--------------|--------|----------|-------------|
| url        | string | No       | GitLab URL for the namespace (project or group). Required if group_id and project_id are missing. |
| group_id   | string | No       | ID or path of the group. Required if url and project_id are missing. |
| project_id | string | No       | ID or path of the project. Required if url and group_id are missing. |

Example:

```plaintext
List the work item types available in the gitlab-org group
```

## list_projects

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/250301) in GitLab 19.4.

This tool is part of the [core](by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server.md) toolset.

Without group_id, lists projects where you have at least the Guest role by default;
pass min_access_level to raise the threshold. With group_id, lists every project in
that group and its subgroups regardless of access level; adding min_access_level or
visibility narrows the listing to that group only, not its subgroups, because GitLab
does not support combining subgroup traversal with those filters when listing a
group's projects.

| Parameter          | Type    | Required | Description |
|--------------------|---------|----------|-------------|
| group_id         | string  | No       | ID or full path of a group. Omit to list across the whole instance, defaulting to projects where you have at least the Guest role. |
| min_access_level | string  | No       | Minimum access level a project must grant you to be included. One of guest, planner, reporter, developer, maintainer, or owner. |
| search           | string  | No       | Search projects by name, path, or description. |
| visibility       | string  | No       | Filter by visibility level: public, internal, or private. |
| archived         | string  | No       | Filter by archived state: only, include, or exclude (default). |
| after            | string  | No       | Cursor for forward pagination. |
| first            | integer | No       | Number of projects to return for forward pagination. Default is 20, maximum is 100. |

When you provide group_id, the response includes subgroupsIncluded: true when the
listing covers the group's subgroups, false when min_access_level or visibility
narrowed the listing to that group only.

Example:

```plaintext
List my projects
```

## get_group

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/work_items/635914) in GitLab 19.6.

This tool is part of the [core](by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server.md) toolset.

Returns the following metadata for a single GitLab group:

- Numeric ID
- Full path
- Name
- Visibility
- Parent
- Web URL

Provide either the url or group_id.

| Parameter  | Type   | Required | Description |
|------------|--------|----------|-------------|
| url      | string | No       | URL of the group. |
| group_id | string | No       | ID or full path of the group, for example gitlab-org/quality. |

The response includes id, fullPath, name, visibility, webUrl, and parent.
The parent field contains the numeric ID of the parent group.
It is null for a top-level group or when you do not have access to the parent group.
To discover groups, use list_groups.

Example:

```plaintext
What is the ID and visibility of gitlab-org/quality?
```
