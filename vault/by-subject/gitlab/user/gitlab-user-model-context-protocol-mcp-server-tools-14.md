---
title: "GitLab MCP server tools: `accept_merge_request`"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use GitLab MCP server tools: `accept_merge_request`."
relates_to: ["gitlab-user-model-context-protocol-mcp-server-tools", "gitlab-user-model-context-protocol-mcp-server-tools-13", "gitlab-user-model-context-protocol-mcp-server-tools-15"]
---

# GitLab MCP server tools

> Source: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use GitLab MCP server tools: `accept_merge_request`.

## `accept_merge_request`

{{< history >}}

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/work_items/617968) in GitLab 19.4.

{{< /history >}}

Merges a merge request, or schedules it to merge automatically. Without `strategy`, the merge
starts immediately and completes asynchronously. With `strategy`, auto-merge is armed and the
merge request merges once its checks pass. To approve a merge request instead, use the
`save_merge_request_review` tool.

Calls against a merge request that is already merged succeed with status `already_merged`,
and calls with a `strategy` against a merge request that is already scheduled succeed with
status `already_scheduled`.

| Parameter                     | Type    | Required | Description |
|-------------------------------|---------|----------|-------------|
| `url`                         | string  | No       | GitLab URL of the merge request. Provide this, or `project_id` and `merge_request_iid`. |
| `project_id`                  | string  | No       | ID or path of the project. Required if `url` is missing. |
| `merge_request_iid`           | integer | No       | Internal ID of the merge request. Required if `url` is missing. |
| `sha`                         | string  | Yes      | Head SHA guard. When it no longer matches the merge request head, the merge is refused. Pass the `diff_head_sha` returned by `get_merge_request`. |
| `strategy`                    | string  | No       | Auto-merge strategy, for example `merge_when_checks_pass`. When given, arms auto-merge instead of merging immediately. |
| `squash`                      | boolean | No       | Squash the commits into a single commit on merge. |
| `commit_message`              | string  | No       | Custom merge commit message. |
| `squash_commit_message`       | string  | No       | Custom squash commit message. Applies when `squash` is `true`. |
| `should_remove_source_branch` | boolean | No       | Remove the source branch after merging. |

Example:

## `accept_merge_request` (cont. 1)

```plaintext
Merge merge request 42 in project gitlab-org/gitlab once its checks pass, and remove the source branch
```

## `add_branch`

{{< history >}}

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/work_items/605877) in GitLab 19.3. `create_branch` is also accepted as an alias.

{{< /history >}}

Adds a branch to a GitLab project from a source ref.

| Parameter    | Type   | Required | Description |
|--------------|--------|----------|-------------|
| `url`        | string | No       | GitLab URL of the project. Provide this, or `project_id`. |
| `project_id` | string | No       | ID or path of the project. Required if `url` is not provided. |
| `branch`     | string | Yes      | Name of the new branch. |
| `ref`        | string | Yes      | Branch name or commit SHA to create the new branch from. |

Example:

```plaintext
Create a branch named feature/x from main in project gitlab-org/gitlab
```
