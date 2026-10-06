---
title: "GitLab MCP server tools: `list_work_items` (cont. 2)"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use GitLab MCP server tools: `list_work_items` (cont. 2)."
relates_to: ["gitlab-user-model-context-protocol-mcp-server-tools", "gitlab-user-model-context-protocol-mcp-server-tools-27", "gitlab-user-model-context-protocol-mcp-server-tools-29"]
---

# GitLab MCP server tools

> Source: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use GitLab MCP server tools: `list_work_items` (cont. 2).

## `list_work_items` (cont. 2)

| Parameter               | Type    | Required | Description |
|-------------------------|---------|----------|-------------|
| `due_after`             | string  | No       | Due after this time (ISO 8601; date-only means start of day, offsets honored). |
| `due_before`            | string  | No       | Due before this time (ISO 8601; date-only means start of day, offsets honored). |
| `sort`                  | string  | No       | Sort order, for example `UPDATED_DESC`. Default `CREATED_DESC`. |
| `first`                 | integer | No       | Number of work items to return. Default 20, maximum 100. |
| `after`                 | string  | No       | Cursor for forward pagination. |
| `health_status_filter`  | string  | No       | Ultimate only. `onTrack`, `needsAttention`, or `atRisk`. |
| `status`                | object  | No       | Ultimate only. Filter by custom status name, for example `{"name": "In progress"}`. |

Example:

```plaintext
List my open tasks in the gitlab-org group updated this month.
```

## `get_work_item_types`

{{< history >}}

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/237071) in GitLab 19.1.

{{< /history >}}

Lists the work item types available in a namespace (group or project), including
system-defined types (such as Issue, Epic, and Task) and custom types.
Each returned type includes its global ID, name, icon, and the widget types enabled on it,
so you can avoid setting fields the type does not support.

| Parameter    | Type   | Required | Description |
|--------------|--------|----------|-------------|
| `url`        | string | No       | GitLab URL for the namespace (project or group). Required if `group_id` and `project_id` are missing. |
| `group_id`   | string | No       | ID or path of the group. Required if `url` and `project_id` are missing. |
| `project_id` | string | No       | ID or path of the project. Required if `url` and `group_id` are missing. |

Example:

```plaintext
List the work item types available in the gitlab-org group
```

## `list_projects`

{{< history >}}

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/250301) in GitLab 19.4.

{{< /history >}}

Without `group_id`, lists projects where you have at least the Guest role by default;
pass `min_access_level` to raise the threshold. With `group_id`, lists every project in
that group and its subgroups regardless of access level; adding `min_access_level` or
`visibility` narrows the listing to that group only, not its subgroups, because GitLab
does not support combining subgroup traversal with those filters when listing a
group's projects.

| Parameter          | Type    | Required | Description |
|--------------------|---------|----------|-------------|
| `group_id`         | string  | No       | ID or full path of a group. Omit to list across the whole instance, defaulting to projects where you have at least the Guest role. |
| `min_access_level` | string  | No       | Minimum access level a project must grant you to be included. One of `guest`, `planner`, `reporter`, `developer`, `maintainer`, or `owner`. |
| `search`           | string  | No       | Search projects by name, path, or description. |
| `visibility`       | string  | No       | Filter by visibility level: `public`, `internal`, or `private`. |
| `archived`         | string  | No       | Filter by archived state: `only`, `include`, or `exclude` (default). |
| `after`            | string  | No       | Cursor for forward pagination. |
| `first`            | integer | No       | Number of projects to return for forward pagination. Default is 20, maximum is 100. |

When you provide `group_id`, the response includes `subgroupsIncluded`: `true` when the
listing covers the group's subgroups, `false` when `min_access_level` or `visibility`
narrowed the listing to that group only.

Example:

```plaintext
List my projects
```
