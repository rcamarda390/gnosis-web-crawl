---
title: "GitLab MCP server tools: `fork_repository`"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use GitLab MCP server tools: `fork_repository`."
relates_to: ["gitlab-user-model-context-protocol-mcp-server-tools", "gitlab-user-model-context-protocol-mcp-server-tools-14", "gitlab-user-model-context-protocol-mcp-server-tools-16"]
---

# GitLab MCP server tools

> Source: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use GitLab MCP server tools: `fork_repository`.

## `fork_repository`

{{< history >}}

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/work_items/597680) in GitLab 19.4.

{{< /history >}}

Forks a GitLab project into a namespace.

The fork is created asynchronously. The response contains the new project attributes, including
an `import_status` field, such as `scheduled`, that shows fork progress.

The call fails due to reasons based on the following statuses:

- `409` status when the namespace already has a fork of the project.
- `404` status when the project or namespace doesn't exist, or you don't have
permission to fork the project.

| Parameter        | Type    | Required | Description |
|------------------|---------|----------|-------------|
| `id`             | string  | Yes      | ID or full path of the project. |
| `namespace_id`   | integer | No       | ID of the namespace to fork the project into. |
| `namespace_path` | string  | No       | Path of the namespace to fork the project into. |
| `name`           | string  | No       | Name to assign to the fork. |
| `path`           | string  | No       | Path to assign to the fork. |
| `description`    | string  | No       | Description to assign to the fork. |
| `visibility`     | string  | No       | Visibility of the fork. |

Example:

```plaintext
Fork gitlab-org/gitlab-test into my personal namespace
```

## `list_branches`

{{< history >}}

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/work_items/605849) in GitLab 19.4.

{{< /history >}}

Lists the branches of a GitLab project, optionally filtered by name.

| Parameter  | Type    | Required | Description |
|------------|---------|----------|-------------|
| `id`       | string  | Yes      | ID or full path of the project. |
| `search`   | string  | No       | Filters branches by name. |
| `page`     | integer | No       | Current page number. Default is `1`. |
| `per_page` | integer | No       | Number of items per page. Default is `20`. |

Example:

```plaintext
List branches in gitlab-org/gitlab whose names contain "release"
```

## `get_repository_file`

{{< history >}}

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/248744) in GitLab 19.3.

{{< /history >}}

Retrieves the contents of a single file from a repository at a specific ref.

Content comes from the repository, not from your local filesystem.
The file is returned as committed at `ref`, so uncommitted changes in a local checkout are not included.

| Parameter    | Type    | Required | Description |
|--------------|---------|----------|-------------|
| `url`        | string  | No       | URL of the file, for example `https://gitlab.example.com/my-group/my-project/-/blob/main/app/models/user.rb`. Provide this, or `project_id`, `file_path`, and `ref`. |
| `project_id` | string  | No       | ID or full path of the project. Required if `url` is not provided. If `url` is also provided, both must refer to the same project. |
| `file_path`  | string  | No       | Path of the file relative to the repository root. Required if `url` is not provided. |
| `ref`        | string  | No       | Branch name, tag name, or commit SHA. Use `HEAD` for the default branch. Required if `url` is not provided. |
| `offset`     | integer | No       | Zero-indexed line to start reading from. Default is `0`. |
| `limit`      | integer | No       | Maximum number of lines to return. Default and maximum are `2000`. |

The response contains a `metadata` object with `total_lines`, `returned_lines`, `truncated`, and `size_bytes`.
When the response covers only part of the file, `system_instruction` states the `offset` to use in the next call.

This tool returns text only.
Binary files and files stored in Git LFS return an error.
Files that a project excludes from GitLab Duo context also return an error.

Example:

```plaintext
Show me app/models/user.rb from the main branch of my-group/my-project
```
