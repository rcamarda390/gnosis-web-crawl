---
title: "GitLab MCP server tools: list_todos"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab MCP server tools: list_todos."
relates_to:
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools.md
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools-18.md
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools-20.md
---

# GitLab MCP server tools

> Source: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab MCP server tools: list_todos.

## list_todos

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/work_items/598281) in GitLab 19.6.

This tool is part of the [core](by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server.md) toolset.

Lists your [to-do items](by-subject/gitlab/user/gitlab-user-todos.md), such as review requests, assignments, and mentions.
Returns pending to-do items unless you set state to done.

| Parameter    | Type    | Required | Description |
|--------------|---------|----------|-------------|
| state      | string  | No       | Filter by state: pending or done. Default is pending. |
| action     | string  | No       | Filter by the action that created the to-do item, for example review_requested, assigned, or mentioned. |
| type       | string  | No       | Filter by the type of the to-do item target, for example MERGEREQUEST, ISSUE, or WORKITEM. |
| author_id  | integer | No       | Filter by the numeric ID of the user who created the to-do item. To look up a user ID, use get_user. |
| project_id | string  | No       | Filter by project. ID or full path of the project. |
| group_id   | string  | No       | Filter by group. ID or full path of the group. |
| first      | integer | No       | Number of to-do items to return for forward pagination. Default is 20, maximum is 100. |
| after      | string  | No       | Cursor for forward pagination. Use pageInfo.endCursor from a previous response. |

Each to-do item includes the following information:

- Numeric id, action, state, body, targetType, targetUrl, and createdAt
- name and iid of its target in targetEntity
- Author
- Project or group it belongs to

To-do item, author, project, and group IDs are returned as numbers (unwrapped from GraphQL global IDs) so they can be passed back into other tools.

Example:

```plaintext
Which merge requests am I asked to review?
```

## list_user_events

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/work_items/635916) in GitLab 19.6.

This tool is part of the [core](by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server.md) toolset.

Retrieves contribution events for a specified user. Does not return events
associated with epics or merge requests. Returns bulk push events with
limited commit details.

| Parameter     | Type    | Required | Description |
|---------------|---------|----------|-------------|
| id          | string  | Yes      | ID or username of the user. |
| action      | string  | No       | Filter events by action type. |
| target_type | string  | No       | Filter events by target type. |
| before      | string  | No       | Return events created before the specified date (YYYY-MM-DD). |
| after       | string  | No       | Return events created after the specified date (YYYY-MM-DD). |
| sort        | string  | No       | Sort results in ascending (asc) or descending (desc) order by creation date. |
| page        | integer | No       | Page number for pagination. |
| per_page    | integer | No       | Number of events to return per page. |

Example:

```plaintext
List recent events for user john_doe
```
