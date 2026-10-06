---
title: "GitLab MCP server tools: `save_work_item` (cont. 1)"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use GitLab MCP server tools: `save_work_item` (cont. 1)."
relates_to: ["gitlab-user-model-context-protocol-mcp-server-tools", "gitlab-user-model-context-protocol-mcp-server-tools-25", "gitlab-user-model-context-protocol-mcp-server-tools-27"]
---

# GitLab MCP server tools

> Source: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use GitLab MCP server tools: `save_work_item` (cont. 1).

## `save_work_item` (cont. 1)

| Parameter          | Type              | Required | Description |
|--------------------|-------------------|----------|-------------|
| `url`              | string            | No       | GitLab URL for the project, group, or work item. Provide exactly one of `url`, `project_id`, or `group_id`. |
| `group_id`         | string            | No       | ID or path of the group. Required if `url` and `project_id` are missing. |
| `project_id`       | string            | No       | ID or path of the project. Required if `url` and `group_id` are missing. |
| `work_item_iid`    | integer           | No       | Positive internal ID of the work item to update. Omit to create a new work item. |
| `title`            | string            | No       | Title of the work item. Required when creating a work item. |
| `type_name`        | string            | No       | Work item type name, for example `Issue`, `Task`, or `Epic`. Required when creating a work item. Valid types depend on the namespace and license. |
| `description`      | string            | No       | Description in GitLab Flavored Markdown. Maximum 1,048,576 characters. |
| `assignee_ids`     | array of integers | No       | User IDs to assign to the work item. Maximum 100 items. |
| `label_ids`        | array of strings  | No       | Label IDs or global IDs. Create only; on update use `add_label_ids` or `remove_label_ids`. Maximum 100 items. |
| `labels`           | array of strings  | No       | Names of the labels to set, resolved in the project or group and its ancestor groups. Create only; on update use `add_labels` or `remove_labels`. Maximum 100 items. |
| `add_label_ids`    | array of strings  | No       | Update only. Label IDs or global IDs to add. Maximum 100 items. |
| `add_labels`       | array of strings  | No       | Update only. Names of the labels to add. Maximum 100 items. |
| `remove_label_ids` | array of strings  | No       | Update only. Label IDs or global IDs to remove. Maximum 100 items. |

## `save_work_item` (cont. 2)

| Parameter          | Type              | Required | Description |
|--------------------|-------------------|----------|-------------|
| `remove_labels`    | array of strings  | No       | Update only. Names of the labels to remove. Maximum 100 items. |
| `milestone_id`     | string            | No       | ID or global ID of the milestone to assign, validated against the project or group and its ancestor groups. Wins over `milestone` when both are given. |
| `milestone`        | string            | No       | Title of the milestone to assign, resolved among the milestones of the project or group and its ancestor groups. |
| `confidential`     | boolean           | No       | Sets the work item confidentiality. |
| `start_date`       | string            | No       | Start date, in `YYYY-MM-DD` format. |
| `due_date`         | string            | No       | Due date, in `YYYY-MM-DD` format. |
| `state`            | string            | No       | Update only. `closed` closes the work item, `opened` reopens it. |
| `parent_id`        | string            | No       | Global ID or numeric ID of the parent work item. |
| `todo_action`      | string            | No       | Update only. `add` adds a to-do for the current user, `mark_as_done` marks to-dos as done. |
| `todo_id`          | string            | No       | Update only. Global ID or numeric ID of the to-do. Omit to update all to-dos on the work item. |
| `health_status`    | string            | No       | Health status. One of `onTrack`, `needsAttention`, or `atRisk`. Ultimate only. |
| `weight`           | integer           | No       | Weight of the work item. Must be 0 or greater. Premium and Ultimate only. |
| `clear_weight`     | boolean           | No       | Update only. Removes the weight. Takes precedence over `weight`. Premium and Ultimate only. |
| `status_id`        | string            | No       | Global ID of the status to set. Premium and Ultimate only. |
