---
title: "GitLab MCP server tools: `save_note`"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use GitLab MCP server tools: `save_note`."
relates_to: ["gitlab-user-model-context-protocol-mcp-server-tools", "gitlab-user-model-context-protocol-mcp-server-tools-10", "gitlab-user-model-context-protocol-mcp-server-tools-12"]
---

# GitLab MCP server tools

> Source: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use GitLab MCP server tools: `save_note`.

## `save_note`

{{< history >}}

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/241114) in GitLab 19.2.
- [Replaced](https://gitlab.com/gitlab-org/gitlab/-/work_items/605848) `create_merge_request_note` and `create_workitem_note` tools in GitLab 19.4. Both original tool names continue to work as aliases.

{{< /history >}}

Adds a comment to a GitLab merge request or work item, or replies to an existing discussion thread,
as the authenticated user.

| Parameter           | Type    | Required | Description |
|---------------------|---------|----------|-------------|
| `url`               | string  | No       | URL of the merge request or work item. The URL determines the target type. |
| `project_id`        | string  | No       | ID or path of the project. Required with `merge_request_iid`, and with `work_item_iid` for project-level work items. |
| `group_id`          | string  | No       | ID or path of the group. Required with `work_item_iid` for group-level work items. |
| `merge_request_iid` | integer | No       | Internal ID of the merge request. Provide with `project_id`. Mutually exclusive with `work_item_iid`. |
| `work_item_iid`     | integer | No       | Internal ID of the work item. Provide with `project_id` or `group_id`. Mutually exclusive with `merge_request_iid`. |
| `body`              | string  | Yes      | Content of the note. Lines cannot start with `/` to avoid triggering quick actions (for example, `/merge`). |
| `internal`          | boolean | No       | Marks the note as internal (visible only to members with at least the Reporter role). Default is `false`. |
| `discussion_id`     | string  | No       | Global ID of the discussion to reply to (in the format `gid://gitlab/Discussion/<id>`). If missing, creates a new top-level note. |

Examples:

- Comment on a merge request:

  ```plaintext
  Reply "Thanks, fixed in the latest push" to merge request 42 in project gitlab-org/gitlab
  ```

- Comment on a work item:

## `save_note` (cont. 1)

  ```plaintext
  Add a comment "This looks good to me" to work item 42 in project gitlab-org/gitlab
  ```

## `get_merge_request_notes`

{{< history >}}

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/597494) in GitLab 19.2.
- [Unlisted](https://gitlab.com/gitlab-org/gitlab/-/work_items/622712) in GitLab 19.5. Superseded by the `notes` facet of [`get_merge_request`](#get_merge_request).

{{< /history >}}

Superseded by [`get_merge_request`](#get_merge_request) with `include: ["notes"]`. This tool no
longer appears in `tools/list` but remains callable while callers migrate.

Retrieves the notes (comments and system notes) for a specific GitLab merge request.

| Parameter           | Type    | Required | Description                                                                                    |
|---------------------|---------|----------|--------------------------------------------------------------------------------------------------|
| `url`               | string  | No       | URL of the GitLab merge request. Required if `project_id` and `merge_request_iid` are missing.   |
| `project_id`        | string  | No       | ID or full path of the project. Required if `url` is missing.                                  |
| `merge_request_iid` | integer | No       | Internal ID of the merge request. Required if `url` is missing.                                |
| `after`             | string  | No       | Cursor for forward pagination.                                                                 |
| `before`            | string  | No       | Cursor for backward pagination.                                                                |
| `first`             | integer | No       | Number of notes to return for forward pagination.                                              |
| `last`              | integer | No       | Number of notes to return for backward pagination.                                             |

Each returned note includes its discussion ID, so related notes can be grouped into threads.

Example:
