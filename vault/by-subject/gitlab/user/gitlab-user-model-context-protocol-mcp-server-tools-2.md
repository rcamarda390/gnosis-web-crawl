---
title: "GitLab MCP server tools: `add_commit` (cont. 1)"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use GitLab MCP server tools: `add_commit` (cont. 1)."
relates_to: ["gitlab-user-model-context-protocol-mcp-server-tools", "gitlab-user-model-context-protocol-mcp-server-tools-3"]
---

# GitLab MCP server tools

> Source: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use GitLab MCP server tools: `add_commit` (cont. 1).

## `add_commit` (cont. 1)

| Field              | Type    | Required | Description |
|--------------------|---------|----------|-------------|
| `action`           | string  | Yes      | The action to perform: `create`, `update`, `delete`, `move`, or `chmod`. |
| `file_path`        | string  | Yes      | Full path to the file. |
| `content`          | string  | No       | File content. Used by `create`, `update`, and `move`. Mutually exclusive with `old_str` and `new_str`. |
| `old_str`          | string  | No       | Existing text to replace in an `update` action. Requires `new_str`. |
| `new_str`          | string  | No       | Replacement text for `old_str` in an `update` action. |
| `previous_path`    | string  | No       | Original file path. Required for `move`. |
| `encoding`         | string  | No       | Encoding of `content`: `text` or `base64`. Default is `text`. |
| `last_commit_id`   | string  | No       | Last known commit ID for the file, used for optimistic concurrency. |
| `execute_filemode` | boolean | No       | Whether the file is executable. Required for `chmod`. |

Partial edits replace exactly one occurrence of `old_str`. If it occurs more than once, provide more surrounding
context. Partial edits read the complete file on the server, so they are not supported for files larger than 10 MiB.
For larger files, commit the full file content instead.

Partial edits are not supported for binary files or for files stored in LFS.

Example:

```plaintext
In project gitlab-org/gitlab, create README.md on branch "docs-update"
with the content "# New title" and commit message "Add README"
```

## `create_issue`

{{< history >}}

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/203055) in GitLab 18.4.
- [Unlisted](https://gitlab.com/gitlab-org/gitlab/-/work_items/625129) in GitLab 19.4. Superseded by [`save_work_item`](#save_work_item).

{{< /history >}}

Superseded by [`save_work_item`](#save_work_item), which resolves milestone titles and
label names in the same places (the project and its ancestor groups) but is stricter
about names it cannot find: `create_issue` creates label names that don't exist yet and
silently drops an unknown milestone title, while `save_work_item` returns an error naming
anything it cannot find. This tool no longer appears in `tools/list` but remains callable
while callers migrate.

Creates a new issue in a GitLab project.

| Parameter      | Type              | Required | Description |
|----------------|-------------------|----------|-------------|
| `id`           | string            | Yes      | ID or full path of the project. |
| `title`        | string            | Yes      | Title of the issue. |
| `description`  | string            | No       | Description of the issue. |
| `assignee_ids` | array of integers | No       | Array of IDs of assigned users. |
| `milestone_id` | integer           | No       | ID of the milestone. |
| `labels`       | array of strings  | No       | Array of label names. |
| `confidential` | boolean           | No       | Sets the issue to confidential. Default is `false`. |
| `epic_id`      | integer           | No       | ID of the linked epic. |

Example:

```plaintext
Create a new issue titled "Fix login bug" in project 123 with description
"Users cannot log in with special characters in password"
```

## `get_issue`

{{< history >}}

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/201838) in GitLab 18.4.
- [Unlisted](https://gitlab.com/gitlab-org/gitlab/-/work_items/628333) in GitLab 19.4. Superseded by [`get_work_item`](#get_work_item).

{{< /history >}}

Superseded by [`get_work_item`](#get_work_item), which covers issues and other work item
types. This tool no longer appears in `tools/list` but remains callable while callers migrate.

Retrieves detailed information about a specific GitLab issue.

| Parameter   | Type    | Required | Description |
|-------------|---------|----------|-------------|
| `id`        | string  | Yes      | ID or full path of the project. |
| `issue_iid` | integer | Yes      | Internal ID of the issue. |

Example:

```plaintext
Get details for issue 42 in project 123
```
