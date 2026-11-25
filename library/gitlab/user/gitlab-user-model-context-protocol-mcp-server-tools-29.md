---
title: "GitLab MCP server tools: list_pipeline_schedules"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab MCP server tools: list_pipeline_schedules."
relates_to:
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools.md
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools-28.md
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools-30.md
---

# GitLab MCP server tools

> Source: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab MCP server tools: list_pipeline_schedules.

## list_pipeline_schedules

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/work_items/635913) in GitLab 19.6.

This tool is part of the [ci](by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server.md) toolset.

Lists pipeline schedules for a GitLab project.

| Parameter  | Type    | Required | Description |
|------------|---------|----------|-------------|
| id       | string  | Yes      | ID or full path of the project. |
| scope    | string  | No       | Filters schedules by status: active or inactive. |
| page     | integer | No       | Page number to retrieve. Default is 1. |
| per_page | integer | No       | Number of items per page. Default is 20, maximum is 100. |

The response includes inputs only for the schedule owner and users with the Maintainer or Owner role.

Example:

```plaintext
List active pipeline schedules for project gitlab-org/gitlab
```

## save_pipeline

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/work_items/605855) in GitLab 19.3.
- update action [introduced](https://gitlab.com/gitlab-org/gitlab/-/work_items/619469) in GitLab 19.4.
- merge_request_iid parameter [added](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/264858) in GitLab 19.6.

This tool is part of the [ci](by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server.md) toolset.

Runs, retries, cancels, or renames a CI/CD pipeline in a GitLab project. To list pipelines,
use the list_pipelines tool instead.

If a fine-grained token can create, retry, or cancel a pipeline but cannot read the result,
the tool reports success and lists the missing read permissions.
Do not repeat a successful create call because it creates another pipeline.

## save_pipeline (cont. 1)

| Parameter           | Type    | Required    | Description |
|---------------------|---------|-------------|-------------|
| url               | string  | No          | GitLab URL of the project. Used only to create a pipeline. Provide this, or project_id. |
| project_id        | string  | No          | ID or full path of the project. Used only to create a pipeline. Provide this, or url. |
| merge_request_iid | integer | No          | Internal ID of a merge request to create a pipeline for. |
| pipeline_id       | integer | No          | ID of an existing pipeline to target. When set, requires action. Omit to create a new pipeline. |
| action            | string  | No          | Lifecycle action to perform on pipeline_id: retry, cancel, or update. Required when pipeline_id is set. |
| ref               | string  | No          | Branch or tag name. Required to create a pipeline on a branch or tag (when pipeline_id and merge_request_iid are absent). |
| name              | string  | No          | New pipeline name. Required for action: "update". |
| variables         | array   | No          | Pipeline variables in array format ([{key, value, variable_type}]). |
| inputs            | hash    | No          | Pipeline input parameters as key-value pairs. |

Examples:

- Create a pipeline:

  ```plaintext
  Create a pipeline on the main branch for project gitlab-org/gitlab
  ```

- Create a pipeline for a merge request:

  ```plaintext
  Create a pipeline for merge request 42 in project gitlab-org/gitlab
  ```

- Retry a pipeline:

  ```plaintext
  Retry failed jobs in pipeline 12345 for project gitlab-org/gitlab
  ```

- Cancel a pipeline:

  ```plaintext
  Cancel pipeline 12345 in project gitlab-org/gitlab
  ```

- Rename a pipeline:

  ```plaintext
  Rename pipeline 12345 to "Nightly security scan" in project gitlab-org/gitlab
  ```
