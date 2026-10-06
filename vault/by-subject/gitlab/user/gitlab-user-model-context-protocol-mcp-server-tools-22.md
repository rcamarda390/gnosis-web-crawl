---
title: "GitLab MCP server tools: `get_work_item` (cont. 1)"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use GitLab MCP server tools: `get_work_item` (cont. 1)."
relates_to: ["gitlab-user-model-context-protocol-mcp-server-tools", "gitlab-user-model-context-protocol-mcp-server-tools-21", "gitlab-user-model-context-protocol-mcp-server-tools-23"]
---

# GitLab MCP server tools

> Source: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use GitLab MCP server tools: `get_work_item` (cont. 1).

## `get_work_item` (cont. 1)

| Parameter                       | Type    | Required | Description |
|---------------------------------|---------|----------|-------------|
| `url`                           | string  | No       | GitLab URL of the work item (a `/-/work_items/`, `/-/issues/`, or `/-/epics/` URL). Provide this, or `work_item_iid` with `group_id` or `project_id`. |
| `group_id`                      | string  | No       | ID or path of the group. Required if `url` and `project_id` are missing. |
| `project_id`                    | string  | No       | ID or path of the project. Required if `url` and `group_id` are missing. |
| `work_item_iid`                 | integer | No       | Internal ID of the work item. Required if `url` is missing. |
| `include`                       | array   | No       | Associated data to return. One of `notes` or `related_merge_requests`, one facet per call. For the newest notes, use `notes_last` without `notes_first` or `notes_after`. |
| `notes_first`                   | integer | No       | Number of notes to return after the cursor (forward pagination). Default 100, maximum 100. |
| `notes_after`                   | string  | No       | Cursor for forward pagination of notes. Use `pageInfo.endCursor` from a previous response. |
| `notes_last`                    | integer | No       | Number of notes to return before the cursor (backward pagination). Default 100, maximum 100. |
| `notes_before`                  | string  | No       | Cursor for backward pagination of notes. Use `pageInfo.startCursor` from a previous response. |
| `related_merge_requests_first`  | integer | No       | Number of related merge requests to return. Default 20, maximum 100. |
| `related_merge_requests_after`  | string  | No       | Cursor for forward pagination of related merge requests. |
| `mr_page_size`                  | integer | No       | Deprecated: use `related_merge_requests_first` instead. |

## `get_work_item` (cont. 2)

| Parameter                       | Type    | Required | Description |
|---------------------------------|---------|----------|-------------|
| `mr_pagination_cursor`          | string  | No       | Deprecated: use `related_merge_requests_after` instead. |

The `notes` facet returns up to 100 notes per call and paginates in both directions with
the `notes_*` parameters. The `related_merge_requests` facet is empty for group-level work
items such as epics.

Example:

```plaintext
Get issue 42 in project gitlab-org/gitlab with its related merge requests
```

## `get_workitem_notes`

{{< history >}}

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/581892) in GitLab 18.7.
- [Unlisted](https://gitlab.com/gitlab-org/gitlab/-/work_items/625128) in GitLab 19.4. Superseded by the `notes` facet of [`get_work_item`](#get_work_item).

{{< /history >}}

Superseded by [`get_work_item`](#get_work_item) with `include: ["notes"]`, which paginates
notes in both directions. This tool no longer appears in `tools/list` but remains callable
while callers migrate.

Retrieves all notes (comments) for a specific GitLab work item.

| Parameter       | Type    | Required | Description |
|-----------------|---------|----------|-------------|
| `url`           | string  | No       | URL for the work item. Required if `group_id` or `project_id` and `work_item_iid` are missing. |
| `group_id`      | string  | No       | ID or path of the group. Required if `url` and `project_id` are missing. |
| `project_id`    | string  | No       | ID or path of the project. Required if `url` and `group_id` are missing. |
| `work_item_iid` | integer | No       | Internal ID of the work item. Required if `url` is missing. |
| `after`         | string  | No       | Cursor for forward pagination. |
| `before`        | string  | No       | Cursor for backward pagination. |
| `first`         | integer | No       | Number of notes to return for forward pagination. |
| `last`          | integer | No       | Number of notes to return for backward pagination. |

Example:

```plaintext
Show me all comments on work item 42 in project gitlab-org/gitlab
```
