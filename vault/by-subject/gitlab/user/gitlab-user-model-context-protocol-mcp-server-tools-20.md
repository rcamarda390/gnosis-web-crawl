---
title: "GitLab MCP server tools: `get_artifact_file`"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use GitLab MCP server tools: `get_artifact_file`."
relates_to: ["gitlab-user-model-context-protocol-mcp-server-tools", "gitlab-user-model-context-protocol-mcp-server-tools-19", "gitlab-user-model-context-protocol-mcp-server-tools-21"]
---

# GitLab MCP server tools

> Source: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use GitLab MCP server tools: `get_artifact_file`.

## `get_artifact_file`

{{< history >}}

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/585022) in GitLab 19.5.

{{< /history >}}

Reads a file from inside the artifacts archive of a CI/CD job as text. To discover what a job or
pipeline produced, use the `get_job` or `get_pipeline` tool with `include: artifacts`.

| Parameter       | Type    | Required | Description |
|-----------------|---------|----------|-------------|
| `url`           | string  | No       | URL of the job. Provide this, or `project_id` and `job_id`. |
| `project_id`    | string  | No       | ID or full path of the project. Required if `url` is not provided. |
| `job_id`        | integer | No       | ID of the job. Required if `url` is not provided. |
| `artifact_path` | string  | Yes      | Path of the file inside the artifacts archive, for example `coverage/index.html`. |
| `byte_offset`   | integer | No       | Byte offset to start reading the file from. Default is `0`. |
| `byte_limit`    | integer | No       | Maximum number of bytes to return. Default and maximum is `1048576` (1 MB). |

The tool reads from the archive artifact only. Report artifacts stored as separate files, such as
`junit` or `dotenv` artifacts, are not part of the archive and cannot be read with this tool.

When the file is longer than `byte_limit`, the response reports the total size and tells you the
`byte_offset` to use for the next window. Binary files are not returned; the error names the file,
its size and type, and where to view it in the browser.

Examples:

- Read a test report from a job's artifacts:

  ```plaintext
  Read coverage/index.html from the artifacts of job 88 in project gitlab-org/gitlab
  ```

- Investigate a failed end-to-end test:

  ```plaintext
  Find the JUnit report in the artifacts of job 88 in gitlab-org/gitlab and summarize the failures
  ```

## `list_pipelines`

{{< history >}}

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/work_items/605854) in GitLab 19.3.

{{< /history >}}

Lists pipelines in a GitLab project, with optional filters.

| Parameter        | Type    | Required | Description |
|------------------|---------|----------|-------------|
| `id`             | string  | Yes      | ID or full path of the project. |
| `ref`            | string  | No       | Branch or tag name. Filters pipelines by ref. |
| `status`         | string  | No       | Filters pipelines by status (for example, `running`, `success`, `failed`). |
| `source`         | string  | No       | Filters pipelines by source (for example, `push`, `web`, `schedule`). |
| `created_after`  | string  | No       | Returns pipelines created after the specified datetime (ISO 8601 format). |
| `created_before` | string  | No       | Returns pipelines created before the specified datetime (ISO 8601 format). |
| `order_by`       | string  | No       | Orders pipelines by `id`, `status`, `ref`, `updated_at`, or `user_id`. Default is `id`. |
| `sort`           | string  | No       | Sort direction, `asc` or `desc`. Default is `desc`. |
| `page`           | integer | No       | Current page number. Default is `1`. |
| `per_page`       | integer | No       | Number of items per page. Default is `20`. |

Child pipelines are excluded from the results by default. To return only child pipelines, set `source` to `parent_pipeline`.

The default order (`id`, `desc`) returns pipelines with the highest ID first. ID order usually matches creation order, but the two aren't guaranteed to agree. Use `created_after` or `created_before` to filter by an explicit time boundary. A caller can page through results and stop at the first pipeline outside its target range.

Example:

```plaintext
List all failed pipelines on the main branch for project gitlab-org/gitlab
```
