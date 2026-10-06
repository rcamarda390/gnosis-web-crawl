---
title: "GitLab MCP server tools: `list_tags`"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use GitLab MCP server tools: `list_tags`."
relates_to: ["gitlab-user-model-context-protocol-mcp-server-tools", "gitlab-user-model-context-protocol-mcp-server-tools-17", "gitlab-user-model-context-protocol-mcp-server-tools-19"]
---

# GitLab MCP server tools

> Source: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use GitLab MCP server tools: `list_tags`.

## `list_tags`

{{< history >}}

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/work_items/618493) in GitLab 19.4.

{{< /history >}}

Lists tags in a GitLab project, most recently updated first. If `search` matches a tag name
exactly, GitLab lists that tag first.

| Parameter    | Type    | Required | Description |
|--------------|---------|----------|-------------|
| `url`        | string  | No       | GitLab URL of the project. Required if `project_id` is not provided. |
| `project_id` | string  | No       | ID or full path of the project. Required if `url` is not provided. |
| `search`     | string  | No       | Filter tags by name. Supports `^` to anchor the start, `$` to anchor the end, and `*` as a wildcard. |
| `first`      | integer | No       | Number of tags to return. Default is `20`, maximum is `100`. |
| `after`      | string  | No       | Cursor for forward pagination. Use `metadata.end_cursor` from the previous response. |

Provide exactly one of `url` or `project_id`.

Each entry returns `name` and `commit`, where `commit` holds the tag's tip commit `sha` and
`title`. `commit` is `null` for a tag that points at something other than a commit.

Tag messages are intentionally not returned in this response.

The response also carries a `metadata` object with `has_next_page` and `end_cursor`. When
`has_next_page` is `true`, pass `end_cursor` as `after` to fetch the next page.

To read the full commit a tag points at, use the `get_commit` tool.

Example:

```plaintext
List the most recent tags for the gitlab-org/gitlab project
```

## `get_pipeline`

{{< history >}}

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/work_items/605853) in GitLab 19.3.
- `artifacts` facet [introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/585022) in GitLab 19.5.

{{< /history >}}

Retrieves a pipeline, and optionally its jobs, downstream pipelines, bridge (trigger) jobs, or the
artifacts its jobs produced.

| Parameter     | Type    | Required | Description |
|---------------|---------|----------|-------------|
| `id`          | string  | Yes      | ID or full path of the project. |
| `pipeline_id` | integer | Yes      | ID of the pipeline. |
| `include`     | array   | No       | Facet to include alongside the pipeline, one per call: `jobs`, `downstream_pipelines`, `bridge_jobs`, or `artifacts`. |
| `job_status`  | string  | No       | Filters the `jobs` facet by status (for example, `failed`). Only applies when `include` is `jobs`. |
| `first`       | integer | No       | Number of items to return for the selected `include` facet. For the `artifacts` facet, this is the number of jobs whose artifacts are returned. Default is `20`, maximum is `100`. |
| `after`       | string  | No       | Cursor for forward pagination of the selected `include` facet. Use `page_info.end_cursor` from a previous response. |

A bridge job's `downstream_pipeline` is omitted (`null`) both when the trigger job hasn't
triggered a downstream pipeline yet, and when you don't have access to that pipeline.

Each downstream pipeline includes a `project_full_path`, because a downstream pipeline can belong to
a different project. Use that value as the `id` of a follow-up call.

The `artifacts` facet returns a flat list of artifacts. Each artifact carries its `name`, `size`,
`file_type`, expiry information, and the `job_id` and `job_name` of the job that produced it.
Pagination pages over the pipeline's jobs, not over the artifacts.

Examples:

- Get a pipeline:

  ```plaintext
  Get the status of pipeline 12345 in project gitlab-org/gitlab
  ```

## `get_pipeline` (cont. 1)

- Get a pipeline's failed jobs:

  ```plaintext
  Show me the failed jobs in pipeline 12345 for project gitlab-org/gitlab
  ```

- Get a pipeline's downstream pipelines:

  ```plaintext
  Show me the downstream pipelines triggered by pipeline 12345 in project gitlab-org/gitlab
  ```

- Get the artifacts a pipeline produced:

  ```plaintext
  List the artifacts of pipeline 12345 in project gitlab-org/gitlab
  ```
