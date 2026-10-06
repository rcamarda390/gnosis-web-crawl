---
title: "GitLab MCP server tools: `save_merge_request_review` (cont. 2)"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use GitLab MCP server tools: `save_merge_request_review` (cont. 2)."
relates_to: ["gitlab-user-model-context-protocol-mcp-server-tools", "gitlab-user-model-context-protocol-mcp-server-tools-12", "gitlab-user-model-context-protocol-mcp-server-tools-14"]
---

# GitLab MCP server tools

> Source: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use GitLab MCP server tools: `save_merge_request_review` (cont. 2).

## `save_merge_request_review` (cont. 2)

| Parameter           | Type    | Required | Description |
|---------------------|---------|----------|-------------|
| `comments`          | array   | No       | For `submit_review`, 1-20 diff comments. Each entry takes `file` and `body` (required), and `old_line`, `new_line`, and `suggestion` (optional). Required for that method. `file` is the post-change path; for renamed files, use `create_diff_note` instead. |
| `verdict`           | string  | No       | For `submit_review`, an overall verdict prefixed to the summary note. |
| `summary`           | string  | No       | For `submit_review`, a summary note posted after the diff comments. |
| `summary_internal`  | boolean | No       | For `submit_review`, marks the summary note as internal. |
| `sha`               | string  | No       | For `approve`, a head SHA guard. When given and it no longer matches the merge request head, the approval is refused. Pass the full 40-character `diff_head_sha` returned by `get_merge_request`. |

Example:

```plaintext
Review merge request 42 in project gitlab-org/gitlab and leave your findings as diff comments with a summary
```

## `list_project_members`

{{< history >}}

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/251379) in GitLab 19.4.

{{< /history >}}

Lists the members of a GitLab project with their role and access level.

| Parameter           | Type    | Required | Description |
|---------------------|---------|----------|-------------|
| `project_id`        | string  | Yes      | Full path or numeric ID of the project (for example, `gitlab-org/gitlab` or `278964`). |
| `include_inherited` | boolean | No       | Also return members who inherit their role from a parent group or a subgroup of the project. Defaults to `false`. |
| `query`             | string  | No       | Return only members whose name or username contains this text. |
| `first`             | integer | No       | Number of members to return for forward pagination (default 20, maximum 100). |
| `after`             | string  | No       | Cursor for forward pagination. |

For each member, the response returns the user ID, username, name, numeric `access_level`,
the matching `access_level_name` (for example, `Maintainer`), and the membership `expires_at` date.
Members who were invited by email but have not accepted their invitation yet are not returned.

Each call returns a single page of results.
If more pages exist, the response `metadata` includes an `end_cursor` you can pass as `after` to fetch the next page.

Example:

```plaintext
Who are the maintainers of gitlab-org/gitlab?
```

## `get_user`

{{< history >}}

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/253176) in GitLab 19.4.

{{< /history >}}

Gets a single GitLab user. Use this tool to resolve a username, or your own account, to a numeric
user ID. For example, use it before you set assignees or reviewers with other tools.

Provide exactly one of `username`, `id`, or `me`.

| Parameter  | Type    | Required | Description |
|------------|---------|----------|-------------|
| `username` | string  | No       | Username of the user to look up. |
| `id`       | integer | No       | Numeric ID of the user to look up. |
| `me`       | boolean | No       | Set to `true` to look up the authenticated user. Omit `username` and `id` when set. Set to `false` to not use this parameter. |

The response returns the user's numeric `id`, `username`, `name`, `state`, and `web_url`.

Example:

```plaintext
What is my GitLab user ID?
```
