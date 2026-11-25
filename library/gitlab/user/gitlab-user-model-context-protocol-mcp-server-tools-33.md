---
title: "GitLab MCP server tools: link_work_items"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab MCP server tools: link_work_items."
relates_to:
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools.md
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools-32.md
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools-34.md
---

# GitLab MCP server tools

> Source: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab MCP server tools: link_work_items.

## link_work_items

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/230221) in GitLab 19.0.
- Plain iids for work_items_ids [introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/254551) in GitLab 19.4.

This tool is part of the [work_items](by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server.md) toolset.

Links a work item to one or more other work items with a relationship type.

| Parameter        | Type             | Required | Description |
|------------------|------------------|----------|-------------|
| work_items_ids | array            | Yes      | Work items to link to: plain iids, resolved in the same project or group as the source, or global IDs (gid://gitlab/WorkItem/<id>) for work items in other projects or groups. Maximum 10 items. |
| url            | string           | No       | URL for the source work item. Required if group_id or project_id and work_item_iid are missing. |
| group_id       | string           | No       | ID or path of the group. Required if url and project_id are missing. |
| project_id     | string           | No       | ID or path of the project. Required if url and group_id are missing. |
| work_item_iid  | integer          | No       | Internal ID of the source work item. Required if url is missing. |
| link_type      | string           | No       | Type of relationship. One of relates_to, blocks, or blocked_by. Default is relates_to. The blocks and blocked_by types require GitLab Premium or Ultimate. |

Example:

```plaintext
Mark work item 42 in project gitlab-org/gitlab as blocked by work item 40
```

## get_saved_view_work_items

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/227911) in GitLab 18.11.
- [Changed](https://gitlab.com/gitlab-org/gitlab/-/work_items/631461) to accept a numeric saved_view_id and return display settings in GitLab 19.6.

This tool is part of the [work_items](by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server.md) toolset.

Retrieves a saved view and its list of work items from a namespace. The tool applies the
filters and the sort order in the saved view to the returned work items. The output also
includes the display settings of the saved view.

| Parameter       | Type    | Required | Description |
|-----------------|---------|----------|-------------|
| saved_view_id | string  | Yes      | Numeric ID (for example, 42) or global ID (gid://gitlab/WorkItems::SavedViews::SavedView/42) of the saved view. |
| url           | string  | No       | URL for the namespace (project or group). Required if group_id or project_id is missing. |
| group_id      | string  | No       | ID or path of the group. Required if url and project_id are missing. |
| project_id    | string  | No       | ID or path of the project. Required if url and group_id are missing. |
| after         | string  | No       | Cursor for forward pagination. |
| first         | integer | No       | Number of work items to return. Maximum 100. |

Example:

```plaintext
Show me the work items in this saved view: <URL>
```
