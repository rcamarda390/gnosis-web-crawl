---
title: "GitLab MCP server tools: `save_work_item` (cont. 3)"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use GitLab MCP server tools: `save_work_item` (cont. 3)."
relates_to: ["gitlab-user-model-context-protocol-mcp-server-tools", "gitlab-user-model-context-protocol-mcp-server-tools-26", "gitlab-user-model-context-protocol-mcp-server-tools-28"]
---

# GitLab MCP server tools

> Source: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use GitLab MCP server tools: `save_work_item` (cont. 3).

## `save_work_item` (cont. 3)

| Parameter          | Type              | Required | Description |
|--------------------|-------------------|----------|-------------|
| `is_fixed`         | boolean           | No       | Whether start and due dates are fixed. When `false`, dates roll up from child items and `start_date` and `due_date` are ignored. Premium and Ultimate only. |
| `agent_plan`       | string            | No       | Markdown content of the agent plan. Ultimate only. Requires the workplan feature. |
| `readiness_score`  | integer           | No       | Readiness score of the agent plan, from 0 to 100. Ultimate only. Requires the `workplan_score` feature flag. Returns an error when the flag is disabled. |

Example:

```plaintext
Create a task "Update the onboarding guide" in project gitlab-org/gitlab and assign it to me
```

## `list_work_items`

{{< history >}}

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/work_items/605850) in GitLab 19.4.

{{< /history >}}

Lists or searches work items (issues, incidents, test cases, requirements, tasks, tickets,
objectives, key results, epics) in a group or project. Group scope includes work items of
descendant projects and subgroups. Each result contains only the ID, IID, title, state, web URL,
full reference, created and updated timestamps, and work item type, with cursor pagination.
Use `get_work_item` to read one work item in depth.

## `list_work_items` (cont. 1)

| Parameter               | Type    | Required | Description |
|-------------------------|---------|----------|-------------|
| `url`                   | string  | No       | GitLab URL for the project or group. Provide exactly one of `url`, `group_id`, or `project_id`. |
| `group_id`              | string  | No       | ID or path of the group. Required if `url` and `project_id` are missing. |
| `project_id`            | string  | No       | ID or path of the project. Required if `url` and `group_id` are missing. |
| `state`                 | string  | No       | Filter by state: `opened`, `closed`, or `all` (default). |
| `search`                | string  | No       | Free-text search in title and description. |
| `author_username`       | string  | No       | Username of the author. |
| `assignee_usernames`    | array   | No       | Usernames of assignees. A work item must match all of them. Maximum 100 values. |
| `label_name`            | array   | No       | Label names. A work item must have all of them. Maximum 100 values. |
| `milestone_title`       | array   | No       | Milestone titles. Cannot be combined with `milestone_wildcard_id`. Maximum 100 values. |
| `milestone_wildcard_id` | string  | No       | `NONE`, `ANY`, `STARTED`, or `UPCOMING`. Cannot be combined with `milestone_title`. |
| `types`                 | array   | No       | Work item types to include, for example `["ISSUE", "TASK"]`. |
| `created_after`         | string  | No       | Created after this time (ISO 8601; date-only means start of day, offsets honored). |
| `created_before`        | string  | No       | Created before this time (ISO 8601; date-only means start of day, offsets honored). |
| `updated_after`         | string  | No       | Updated after this time (ISO 8601; date-only means start of day, offsets honored). |
| `updated_before`        | string  | No       | Updated before this time (ISO 8601; date-only means start of day, offsets honored). |
