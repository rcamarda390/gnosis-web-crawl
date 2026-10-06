---
title: "GitLab MCP server tools: `get_pipeline_jobs`"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use GitLab MCP server tools: `get_pipeline_jobs`."
relates_to: ["gitlab-user-model-context-protocol-mcp-server-tools", "gitlab-user-model-context-protocol-mcp-server-tools-18", "gitlab-user-model-context-protocol-mcp-server-tools-20"]
---

# GitLab MCP server tools

> Source: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use GitLab MCP server tools: `get_pipeline_jobs`.

## `get_pipeline_jobs`

{{< history >}}

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/203055) in GitLab 18.4.
- [Unlisted](https://gitlab.com/gitlab-org/gitlab/-/work_items/622712) in GitLab 19.5. Superseded by [`get_pipeline`](#get_pipeline) with `include: ["jobs"]`.

{{< /history >}}

Superseded by [`get_pipeline`](#get_pipeline) with `include: ["jobs"]`, which returns jobs alongside
the rest of the pipeline's data in a single call. The `jobs` facet returns fewer fields per job:
it does not include `failure_reason`, `duration`, `queued_duration`, or timestamps. This tool no
longer appears in `tools/list` but remains callable while callers migrate.

Retrieves the jobs for a specific GitLab CI/CD pipeline.

| Parameter     | Type    | Required | Description |
|---------------|---------|----------|-------------|
| `id`          | string  | Yes      | ID or full path of the project. |
| `pipeline_id` | integer | Yes      | ID of the pipeline. |
| `per_page`    | integer | No       | Number of jobs per page. |
| `page`        | integer | No       | Current page number. |

Example:

```plaintext
Show me all jobs in pipeline 12345 for project gitlab-org/gitlab
```

## `get_job`

{{< history >}}

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/work_items/605856) in GitLab 19.3.
- [Renamed](https://gitlab.com/gitlab-org/gitlab/-/work_items/605856) from `get_job_log` in GitLab 19.3. `get_job_log` continues to work as an alias and always returns the `log` facet, capped at `byte_limit`.
- `artifacts` facet [introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/585022) in GitLab 19.5.

{{< /history >}}

Gets a CI/CD job's metadata, and optionally its trace/log or the artifacts it produced.

| Parameter     | Type    | Required | Description |
|---------------|---------|----------|-------------|
| `id`          | string  | Yes      | ID or full path of the project. |
| `job_id`      | integer | Yes      | ID of the job. |
| `include`     | array   | No       | Facet to include alongside the job, one per call: `log` or `artifacts`. |
| `byte_offset` | integer | No       | Byte offset to start reading the job's log from. Only applies when `include` is `log`. Default is `0`. |
| `byte_limit`  | integer | No       | Maximum number of bytes of the job's log to return. Only applies when `include` is `log`. Default and maximum is `512000`. |

When the log is longer than `byte_limit`, the response reports the total size and tells you the
`byte_offset` to use for the next window.

The `artifacts` facet lists every artifact the job produced, with its `name`, `size`, `file_type`,
and expiry information.

Examples:

- Get a job's metadata:

  ```plaintext
  Get the status of job 88 in project gitlab-org/gitlab
  ```

- Get a job's log:

  ```plaintext
  Show me the log output for job 88 in project gitlab-org/gitlab
  ```

- Get a job's artifacts:

  ```plaintext
  What artifacts did job 88 in project gitlab-org/gitlab produce?
  ```
