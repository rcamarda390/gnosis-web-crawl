---
title: "GitLab MCP server tools: get_work_item (cont. 2)"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab MCP server tools: get_work_item (cont. 2)."
relates_to:
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools.md
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools-31.md
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools-33.md
---

# GitLab MCP server tools

> Source: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab MCP server tools: get_work_item (cont. 2).

## get_work_item (cont. 2)

| Parameter                       | Type    | Required | Description |
|---------------------------------|---------|----------|-------------|
| discussions_filter            | string  | No       | Which discussions to return: all_notes (default), only_comments to leave out system notes, or only_activity for system notes only. |
| related_merge_requests_first  | integer | No       | Number of related merge requests to return. Default 20, maximum 100. |
| related_merge_requests_after  | string  | No       | Cursor for forward pagination of related merge requests. |

The notes facet returns up to 100 notes per call and paginates in both directions with
the notes_* parameters. Each note includes discussion.id, the ID of the thread it belongs to,
so you can group notes by thread.

Use discussions for thread structure and resolution state,
and notes for a flat chronological history.

The discussions facet returns the threads on the work item. Each discussion includes its
resolvable and resolved state and its notes, so you can find the threads that are still
unresolved. An unresolved thread has resolvable set to true and resolved set to false.
It paginates forward only with the discussions_* parameters, and a discussion
is never split across pages.

The related_merge_requests facet is empty for group work items such as epics.

Example:

```plaintext
Get issue 42 in project gitlab-org/gitlab with its related merge requests
```

## get_workitem_notes

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/581892) in GitLab 18.7.
- [Unlisted](https://gitlab.com/gitlab-org/gitlab/-/work_items/625128) in GitLab 19.4. Superseded by the notes facet of get_work_item.

This tool is part of the [work_items](by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server.md) toolset.

Superseded by get_work_item with include: ["notes"], which paginates
notes in both directions. This tool no longer appears in tools/list but remains callable
while callers migrate.

Retrieves all notes (comments) for a specific GitLab work item.

| Parameter       | Type    | Required | Description |
|-----------------|---------|----------|-------------|
| url           | string  | No       | URL for the work item. Required if group_id or project_id and work_item_iid are missing. |
| group_id      | string  | No       | ID or path of the group. Required if url and project_id are missing. |
| project_id    | string  | No       | ID or path of the project. Required if url and group_id are missing. |
| work_item_iid | integer | No       | Internal ID of the work item. Required if url is missing. |
| after         | string  | No       | Cursor for forward pagination. |
| before        | string  | No       | Cursor for backward pagination. |
| first         | integer | No       | Number of notes to return for forward pagination. |
| last          | integer | No       | Number of notes to return for backward pagination. |

Example:

```plaintext
Show me all comments on work item 42 in project gitlab-org/gitlab
```
