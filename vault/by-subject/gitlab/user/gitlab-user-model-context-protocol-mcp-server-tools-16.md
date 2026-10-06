---
title: "GitLab MCP server tools: `list_repository_tree`"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use GitLab MCP server tools: `list_repository_tree`."
relates_to: ["gitlab-user-model-context-protocol-mcp-server-tools", "gitlab-user-model-context-protocol-mcp-server-tools-15", "gitlab-user-model-context-protocol-mcp-server-tools-17"]
---

# GitLab MCP server tools

> Source: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use GitLab MCP server tools: `list_repository_tree`.

## `list_repository_tree`

{{< history >}}

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/work_items/605873) in GitLab 19.4.

{{< /history >}}

Lists the files and directories in a GitLab repository at a given path and ref.
Returns entry metadata only, never file contents. To read the contents of a file,
use [`get_repository_file`](#get_repository_file).

| Parameter    | Type    | Required | Description |
|--------------|---------|----------|-------------|
| `url`        | string  | No       | GitLab URL of the project. Provide exactly one of `url` or `project_id`. |
| `project_id` | string  | No       | ID or full path of the project. Provide exactly one of `url` or `project_id`. |
| `path`       | string  | No       | Path of the directory to list, relative to the repository root. Defaults to the root. |
| `ref`        | string  | No       | Branch name, tag name, or commit SHA. Defaults to the default branch. |
| `recursive`  | boolean | No       | Lists entries of all subdirectories recursively. Default is `false`. |
| `after`      | string  | No       | Cursor for forward pagination. Use `endCursor` from the previous response. |

Each call returns up to 100 entries. When `pageInfo.hasNextPage` is `true`, pass
`pageInfo.endCursor` as `after` to fetch the next page.

Example:

```plaintext
List the files under app/services in gitlab-org/gitlab on the default branch
```

## `get_commit`

{{< history >}}

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/605874) in GitLab 19.3.

{{< /history >}}

Retrieves a single commit's metadata, and optionally its diff or notes.

| Parameter     | Type    | Required | Description |
|---------------|---------|----------|-------------|
| `url`         | string  | No       | URL of the GitLab commit. Required if `project_id` and `commit_sha` are not provided. |
| `project_id`  | string  | No       | ID or full path of the project. Required if `url` is not provided. |
| `commit_sha`  | string  | No       | Commit to look up. Accepts a full or short SHA, branch name, or tag name. Required if `url` is not provided. |
| `include`     | array   | No       | Associated facet to fetch inline, one per call (`diff` or `notes`). Base metadata is always returned. |
| `diff_detail` | string  | No       | Level of detail in the commit diff. Applies only when `include` contains `diff`. Can be either `stats` or `full_patch`. Default is `stats`. |
| `notes_after` | string  | No       | Token to fetch the next page of notes. Applies only when `include` contains `notes`. |
| `notes_first` | integer | No       | Number of notes to return per page (maximum 100). Applies only when `include` contains `notes`. |

With `diff_detail` set to `stats`, the diff facet returns per-file and summary line counts.
With `full_patch`, it returns the patch text.

Example:

```plaintext
Show me commit abc123 in gitlab-org/gitlab with its diff stats
```
