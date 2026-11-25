---
title: "GitLab MCP server tools: save_pipeline_job"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab MCP server tools: save_pipeline_job."
relates_to:
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools.md
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools-29.md
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools-31.md
---

# GitLab MCP server tools

> Source: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab MCP server tools: save_pipeline_job.

## save_pipeline_job

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/work_items/597698) in GitLab 19.6.

This tool is part of the [ci](by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server.md) toolset.

Prerequisites:

- The job must belong to the specified project, be in the manual state, and be playable.
- You must have permission to play the job, including access to any protected environment it deploys to.
- To pass variables, the authenticated user must have permission to override pipeline variables in the project.

The save_pipeline_job plays an existing manual CI/CD job in a GitLab project, optionally with CI/CD variables.

If you play a job, it might trigger a deployment.
Before you play the job, check it with get_job.

Provide either the job's url, or both project_id and job_id.
You can also provide url with project_id, job_id, or both.
All supplied identifiers must refer to the same project and job.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| url | string | No | Full job URL, for example https://gitlab.example.com/group/project/-/jobs/12345. Required if project_id and job_id are not provided. |
| project_id | string | No | ID or full path of the project. Required if url is not provided. |
| job_id | integer | No | ID of the manual job to play. Required if url is not provided. |
| variables | array | No | CI/CD variables in array format ([{key, value, variable_type}]). Each variable requires key and value. The optional variable_type is env_var (default) or file. |

If a fine-grained token can play the job but cannot read the result, the tool reports success
and lists the missing read permissions instead of returning job details.

Returns the following job details:

## save_pipeline_job (cont. 1)

| Field | Type | Description |
|-------|------|-------------|
| id | integer | Job ID. |
| name | string | Job name. |
| status | string | Job status after playing, in lowercase (for example, pending). |
| stage | string | Stage name. |
| pipeline_id | integer | Pipeline ID. |
| web_url | string | URL of the job. |
| pipeline_web_url | string | URL of the pipeline. |

Example:

```plaintext
Check job 12345 in project example/my-project, then play it with DEPLOY_ENV set to staging
```

## manage_pipeline

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/work_items/583826) in GitLab 18.10.
- [Removed](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/247806) the list action in favor of the list_pipelines tool in GitLab 19.3.
- [Removed](https://gitlab.com/gitlab-org/gitlab/-/work_items/605855) the create, retry, and cancel actions in favor of the save_pipeline tool in GitLab 19.3.
- [Unlisted](https://gitlab.com/gitlab-org/gitlab/-/work_items/631276) in GitLab 19.5. To rename a pipeline, use save_pipeline with action: "update".

This tool is part of the [ci](by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server.md) toolset.

> [!warning]
> This tool is no longer listed but remains callable by agents that have an outdated tools list
> or have stored the tool name. To rename a pipeline, use save_pipeline with
> action: "update" instead. Pipeline deletion has no replacement yet.

Updates pipeline metadata or deletes a pipeline in a GitLab project. To create, retry, or cancel a
pipeline, use the save_pipeline tool instead. To list pipelines, use the list_pipelines tool
instead.

| Parameter     | Type    | Required    | Description |
|---------------|---------|-------------|-------------|
| id          | string  | Yes         | ID or full path of the project. |
| pipeline_id | integer | Yes         | ID of the pipeline. If only this parameter is set, deletes a pipeline and all related data. |
| name        | string  | No          | Name of the pipeline. If this parameter and pipeline_id are set, updates the pipeline metadata. |

Examples:

- Update a pipeline:

  ```plaintext
  Rename pipeline 12345 to "My deploy pipeline" in project gitlab-org/gitlab
  ```

- Delete a pipeline:

  ```plaintext
  Delete pipeline 12345 in project gitlab-org/gitlab
  ```
