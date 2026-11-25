---
title: "GitLab MCP server tools: list_work_items (cont. 1)"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab MCP server tools: list_work_items (cont. 1)."
relates_to:
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools.md
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools-37.md
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools-39.md
---

# GitLab MCP server tools

> Source: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab MCP server tools: list_work_items (cont. 1).

## list_work_items (cont. 1)

| Parameter               | Type    | Required | Description |
|-------------------------|---------|----------|-------------|
| url                   | string  | No       | GitLab URL for the project or group. Provide exactly one of url, group_id, or project_id. |
| group_id              | string  | No       | ID or path of the group. Required if url and project_id are missing. |
| project_id            | string  | No       | ID or path of the project. Required if url and group_id are missing. |
| state                 | string  | No       | Filter by state: opened, closed, or all (default). |
| search                | string  | No       | Free-text search in title and description. |
| author_username       | string  | No       | Username of the author. |
| assignee_usernames    | array   | No       | Usernames of assignees. A work item must match all of them. Maximum 100 values. |
| label_name            | array   | No       | Label names. A work item must have all of them. Maximum 100 values. |
| milestone_title       | array   | No       | Milestone titles. Cannot be combined with milestone_wildcard_id. Maximum 100 values. |
| milestone_wildcard_id | string  | No       | NONE, ANY, STARTED, or UPCOMING. Cannot be combined with milestone_title. |
| types                 | array   | No       | Work item types to include, for example ["ISSUE", "TASK"]. |
| parent_iid            | integer | No       | IID of a parent work item in the given project or group. Returns its direct children. |
| created_after         | string  | No       | Created after this time (ISO 8601; date-only means start of day, offsets honored). |
| created_before        | string  | No       | Created before this time (ISO 8601; date-only means start of day, offsets honored). |
| updated_after         | string  | No       | Updated after this time (ISO 8601; date-only means start of day, offsets honored). |

## list_work_items (cont. 2)

| Parameter               | Type    | Required | Description |
|-------------------------|---------|----------|-------------|
| updated_before        | string  | No       | Updated before this time (ISO 8601; date-only means start of day, offsets honored). |
| due_after             | string  | No       | Due after this time (ISO 8601; date-only means start of day, offsets honored). |
| due_before            | string  | No       | Due before this time (ISO 8601; date-only means start of day, offsets honored). |
| sort                  | string  | No       | Sort order, for example UPDATED_DESC. Default CREATED_DESC. |
| first                 | integer | No       | Number of work items to return. Default 20, maximum 100. |
| after                 | string  | No       | Cursor for forward pagination. |
| health_status_filter  | string  | No       | Ultimate only. onTrack, needsAttention, or atRisk. |
| status                | object  | No       | Ultimate only. Filter by custom status name, for example {"name": "In progress"}. |

Example:

```plaintext
List my open tasks in the gitlab-org group updated this month.
```
