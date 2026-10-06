---
title: "GitLab MCP server tools: `save_pipeline`"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use GitLab MCP server tools: `save_pipeline`."
relates_to: ["gitlab-user-model-context-protocol-mcp-server-tools", "gitlab-user-model-context-protocol-mcp-server-tools-20", "gitlab-user-model-context-protocol-mcp-server-tools-22"]
---

# GitLab MCP server tools

> Source: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use GitLab MCP server tools: `save_pipeline`.

## `save_pipeline`

{{< history >}}

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/work_items/605855) in GitLab 19.3.
- `update` action [introduced](https://gitlab.com/gitlab-org/gitlab/-/work_items/619469) in GitLab 19.4.

{{< /history >}}

Runs, retries, cancels, or renames a CI/CD pipeline in a GitLab project. To delete a
pipeline, use the `manage_pipeline` tool instead. To list pipelines, use the
`list_pipelines` tool instead.

| Parameter     | Type    | Required    | Description |
|---------------|---------|-------------|-------------|
| `url`         | string  | No          | GitLab URL of the project. Used only to create a pipeline. Provide this, or `project_id`. |
| `project_id`  | string  | No          | ID or full path of the project. Used only to create a pipeline. Provide this, or `url`. |
| `pipeline_id` | integer | No          | ID of an existing pipeline to target. When set, requires `action`. Omit to create a new pipeline. |
| `action`      | string  | No          | Lifecycle action to perform on `pipeline_id`: `retry`, `cancel`, or `update`. Required when `pipeline_id` is set. |
| `ref`         | string  | No          | Branch or tag name. Required to create a pipeline (when `pipeline_id` is absent). |
| `name`        | string  | No          | New pipeline name. Required for `action: "update"`. |
| `variables`   | array   | No          | Pipeline variables in array format (`[{key, value, variable_type}]`). |
| `inputs`      | hash    | No          | Pipeline input parameters as key-value pairs. |

Examples:

- Create a pipeline:

  ```plaintext
  Create a pipeline on the main branch for project gitlab-org/gitlab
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

## `manage_pipeline`

{{< history >}}

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/work_items/583826) in GitLab 18.10.
- [Removed](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/247806) the `list` action in favor of the `list_pipelines` tool in GitLab 19.3.
- [Removed](https://gitlab.com/gitlab-org/gitlab/-/work_items/605855) the `create`, `retry`, and `cancel` actions in favor of the `save_pipeline` tool in GitLab 19.3.

{{< /history >}}

Updates pipeline metadata or deletes a pipeline in a GitLab project. To create, retry, or cancel a
pipeline, use the `save_pipeline` tool instead. To list pipelines, use the `list_pipelines` tool
instead.

| Parameter     | Type    | Required    | Description |
|---------------|---------|-------------|-------------|
| `id`          | string  | Yes         | ID or full path of the project. |
| `pipeline_id` | integer | Yes         | ID of the pipeline. If only this parameter is set, deletes a pipeline and all related data. |
| `name`        | string  | No          | Name of the pipeline. If this parameter and `pipeline_id` are set, updates the pipeline metadata. |

Examples:

- Update a pipeline:

  ```plaintext
  Rename pipeline 12345 to "My deploy pipeline" in project gitlab-org/gitlab
  ```

- Delete a pipeline:

  ```plaintext
  Delete pipeline 12345 in project gitlab-org/gitlab
  ```

## `get_work_item`

{{< history >}}

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/work_items/605882) in GitLab 19.4.

{{< /history >}}

Retrieves a single work item (issue, epic, task, incident, objective, or key result) with its
type, dates, assignees, labels, milestone, and parent. Optionally includes its notes or the
merge requests related to it. Widgets the work item type does not support are omitted.
