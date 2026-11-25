---
title: "GitLab MCP server tools: save_work_item (cont. 3)"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab MCP server tools: save_work_item (cont. 3)."
relates_to:
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools.md
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools-36.md
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools-38.md
---

# GitLab MCP server tools

> Source: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab MCP server tools: save_work_item (cont. 3).

## save_work_item (cont. 3)

| Parameter          | Type              | Required | Description |
|--------------------|-------------------|----------|-------------|
| clear_weight     | boolean           | No       | Update only. Removes the weight. Takes precedence over weight. Premium and Ultimate only. |
| status_id        | string            | No       | Global ID of the status to set. Premium and Ultimate only. |
| is_fixed         | boolean           | No       | Whether start and due dates are fixed. When false, dates roll up from child items and start_date and due_date are ignored. Premium and Ultimate only. |
| agent_plan       | string            | No       | Markdown content of the agent plan. Premium and Ultimate only. Requires the workplan feature. |
| readiness_score  | integer           | No       | Readiness score of the agent plan, from 0 to 100. Premium and Ultimate only. Requires the workplan feature. |

Example:

```plaintext
Create a task "Update the onboarding guide" in project gitlab-org/gitlab and assign it to me
```

## list_work_item_saved_views

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/265187) in GitLab 19.6.

This tool is part of the [work_items](by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server.md) toolset.

Lists the work item saved views in a project or group.
Provide exactly one of url, group_id, or project_id.
Each saved view in the result has a numeric id.
To get the filters and work items of one saved view, pass its id to get_saved_view_work_items.

| Parameter         | Type    | Required | Description |
|-------------------|---------|----------|-------------|
| url             | string  | No       | URL for the project or group. |
| group_id        | string  | No       | ID or path of the group. |
| project_id      | string  | No       | ID or path of the project. |
| search          | string  | No       | Search saved views by name or description. |
| subscribed_only | boolean | No       | If true, returns only saved views you are subscribed to. |
| sort            | string  | No       | Sort order. ID sorts newest first. NAME_ASC sorts by name. RELATIVE_POSITION sorts by your order of subscribed views and requires subscribed_only: true. Default is ID. |
| after           | string  | No       | Cursor for forward pagination. |
| first           | integer | No       | Number of saved views to return. Maximum 100. |

Example:

```plaintext
List the saved views in group gitlab-org
```

## list_work_items

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/work_items/605850) in GitLab 19.4.
- parent_iid parameter [added](https://gitlab.com/gitlab-org/gitlab/-/work_items/635909) in GitLab 19.6.

This tool is part of the [work_items](by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server.md) toolset.

Lists or searches work items (issues, incidents, test cases, requirements, tasks, tickets,
objectives, key results, epics) in a group or project. Group scope includes work items of
descendant projects and subgroups. Each result contains only the ID, IID, title, state, web URL,
full reference, created and updated timestamps, and work item type, with cursor pagination.
Use get_work_item to read one work item in depth.
