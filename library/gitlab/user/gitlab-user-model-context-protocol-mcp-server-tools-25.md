---
title: "GitLab MCP server tools: get_pipeline"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab MCP server tools: get_pipeline."
relates_to:
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools.md
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools-24.md
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools-26.md
---

# GitLab MCP server tools

> Source: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab MCP server tools: get_pipeline.

## get_pipeline

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/work_items/605853) in GitLab 19.3.
- artifacts facet [introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/585022) in GitLab 19.5.
- Support for child pipeline IDs [introduced](https://gitlab.com/gitlab-org/gitlab/-/work_items/632987) in GitLab 19.6.

This tool is part of the [ci](by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server.md) toolset.

Retrieves a pipeline, and optionally its jobs, downstream pipelines, bridge (trigger) jobs, or the
artifacts its jobs produced.

| Parameter     | Type    | Required | Description |
|---------------|---------|----------|-------------|
| id          | string  | Yes      | ID or full path of the project. |
| pipeline_id | integer | Yes      | ID of the pipeline. |
| include     | array   | No       | Facet to include alongside the pipeline, one per call: jobs, downstream_pipelines, bridge_jobs, or artifacts. |
| job_status  | string  | No       | Filters the jobs facet by status (for example, failed). Only applies when include is jobs. |
| first       | integer | No       | Number of items to return for the selected include facet. For the artifacts facet, this is the number of jobs whose artifacts are returned. Default is 20, maximum is 100. |
| after       | string  | No       | Cursor for forward pagination of the selected include facet. Use page_info.end_cursor from a previous response. |

A bridge job's downstream_pipeline is omitted (null) both when the trigger job hasn't
triggered a downstream pipeline yet, and when you don't have access to that pipeline.

Each downstream pipeline includes a project_full_path, because a downstream pipeline can belong to
a different project. Use that value as the id of a follow-up call.

## get_pipeline (cont. 1)

To inspect a child pipeline, use the id of a pipeline in the downstream_pipelines facet, or the
downstream_pipeline.id of a job in the bridge_jobs facet, as the pipeline_id of a follow-up
call.
For example, pass it with include: ["jobs"] and job_status: "failed" to find the failed jobs
of a child pipeline.

The artifacts facet returns a flat list of artifacts. Each artifact carries its name, size,
file_type, expiry information, and the job_id and job_name of the job that produced it.
Pagination pages over the pipeline's jobs, not over the artifacts.

Examples:

- Get a pipeline:

  ```plaintext
  Get the status of pipeline 12345 in project gitlab-org/gitlab
  ```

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

## get_pipeline_jobs

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/203055) in GitLab 18.4.
- [Unlisted](https://gitlab.com/gitlab-org/gitlab/-/work_items/622712) in GitLab 19.5. Superseded by get_pipeline with include: ["jobs"].

This tool is part of the [ci](by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server.md) toolset.

Superseded by get_pipeline with include: ["jobs"], which returns jobs alongside
the rest of the pipeline's data in a single call. The jobs facet returns fewer fields per job:
it does not include failure_reason, duration, queued_duration, or timestamps. This tool no
longer appears in tools/list but remains callable while callers migrate.

Retrieves the jobs for a specific GitLab CI/CD pipeline.

| Parameter     | Type    | Required | Description |
|---------------|---------|----------|-------------|
| id          | string  | Yes      | ID or full path of the project. |
| pipeline_id | integer | Yes      | ID of the pipeline. |
| per_page    | integer | No       | Number of jobs per page. |
| page        | integer | No       | Current page number. |

Example:

```plaintext
Show me all jobs in pipeline 12345 for project gitlab-org/gitlab
```
