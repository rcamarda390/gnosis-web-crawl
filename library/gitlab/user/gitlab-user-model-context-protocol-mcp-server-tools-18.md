---
title: "GitLab MCP server tools: list_milestones"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab MCP server tools: list_milestones."
relates_to:
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools.md
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools-17.md
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools-19.md
---

# GitLab MCP server tools

> Source: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab MCP server tools: list_milestones.

## list_milestones

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/268735) in GitLab 19.6.

This tool is part of the [core](by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server.md) toolset.

Lists milestones in a GitLab project or group.

| Parameter             | Type    | Required | Description |
|------------------------|---------|----------|-------------|
| url                  | string  | No       | GitLab URL of the project or group. Provide exactly one of url, project_id, or group_id. |
| project_id           | string  | No       | ID or full path of the project. Provide exactly one of url, project_id, or group_id. |
| group_id             | string  | No       | ID or full path of the group. Provide exactly one of url, project_id, or group_id. |
| state                | string  | No       | Filter milestones by state (active or closed). If omitted, returns milestones of all states. |
| search               | string  | No       | Search string to filter milestones by title. |
| include_ancestors    | boolean | No       | Include milestones from parent groups. For a project, includes milestones from the project's parent group and its ancestors. |
| include_descendants  | boolean | No       | Include milestones from subgroups and their projects. Applies only to a group. |
| first                | integer | No       | Number of milestones to return after the cursor (forward pagination). Maximum 100. |
| after                | string  | No       | Cursor for forward pagination of milestones. Use pageInfo.endCursor from a previous response. |

Example:

```plaintext
List the open milestones in project gitlab-org/gitlab
```

## list_project_members

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/251379) in GitLab 19.4.

This tool is part of the [core](by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server.md) toolset.

Lists the members of a GitLab project with their role and access level.

| Parameter           | Type    | Required | Description |
|---------------------|---------|----------|-------------|
| project_id        | string  | Yes      | Full path or numeric ID of the project (for example, gitlab-org/gitlab or 278964). |
| include_inherited | boolean | No       | Also return members who inherit their role from a parent group or a subgroup of the project. Defaults to false. |
| query             | string  | No       | Return only members whose name or username contains this text. |
| first             | integer | No       | Number of members to return for forward pagination (default 20, maximum 100). |
| after             | string  | No       | Cursor for forward pagination. |

For each member, the response returns the user ID, username, name, numeric access_level,
the matching access_level_name (for example, Maintainer), and the membership expires_at date.
Members who were invited by email but have not accepted their invitation yet are not returned.

Each call returns a single page of results.
If more pages exist, the response metadata includes an end_cursor you can pass as after to fetch the next page.

Example:

```plaintext
Who are the maintainers of gitlab-org/gitlab?
```

## get_user

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/253176) in GitLab 19.4.

This tool is part of the [core](by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server.md) toolset.

Gets a single GitLab user. Use this tool to resolve a username, or your own account, to a numeric
user ID. For example, use it before you set assignees or reviewers with other tools.

Provide exactly one of username, id, or me.

| Parameter  | Type    | Required | Description |
|------------|---------|----------|-------------|
| username | string  | No       | Username of the user to look up. |
| id       | integer | No       | Numeric ID of the user to look up. |
| me       | boolean | No       | Set to true to look up the authenticated user. Omit username and id when set. Set to false to not use this parameter. |

The response returns the user's numeric id, username, name, state, and web_url.

Example:

```plaintext
What is my GitLab user ID?
```
