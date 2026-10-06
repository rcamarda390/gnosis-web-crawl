---
title: "GitLab MCP server tools"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use GitLab MCP server tools."
relates_to: ["gitlab-user-model-context-protocol-mcp-server-tools-2"]
---

# GitLab MCP server tools

> Source: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use GitLab MCP server tools.

{{< details >}}

- Tier: Free, Premium, Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated
- Status: Beta

{{< /details >}}

> [!warning]
> To provide feedback on this feature, leave a comment on [issue 630189](https://gitlab.com/gitlab-org/gitlab/-/issues/630189).

The GitLab MCP server provides a set of tools that integrate with your existing GitLab workflows.
You can use these tools to interact directly with GitLab and perform common GitLab operations.

## `get_mcp_server_version`

{{< history >}}

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/200105) in GitLab 18.3.

{{< /history >}}

Returns the current version of the GitLab MCP server.

Example:

```plaintext
What version of the GitLab MCP server am I connected to?
```

## `get_project`

{{< history >}}

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/250430) in GitLab 19.4.

{{< /history >}}

Returns metadata for a single GitLab project: numeric ID, full path, default branch, visibility, and web URL.

| Parameter    | Type   | Required | Description |
|--------------|--------|----------|-------------|
| `url`        | string | No       | URL of the project. Provide exactly one of `url` or `project_id`. |
| `project_id` | string | No       | ID or full path of the project. Provide exactly one of `url` or `project_id`. |

`default_branch` is `null` when the project has no repository yet.
To find a project you cannot name yet, use `search` with the `projects` scope.

Example:

```plaintext
What is the default branch of gitlab-org/gitlab?
```

## `add_commit`

{{< history >}}

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/work_items/605876) in GitLab 19.3.
- `start_sha` and `start_project` parameters [introduced](https://gitlab.com/gitlab-org/gitlab/-/work_items/621972) in GitLab 19.4.

{{< /history >}}

Adds a commit with one or more file actions to a branch in a single call.

| Parameter        | Type             | Required | Description |
|------------------|------------------|----------|-------------|
| `commit_message` | string           | Yes      | Commit message. |
| `actions`        | array of objects | Yes      | File actions to commit as a single batch. |
| `branch`         | string           | Yes      | Name of the branch to commit into. |
| `project_id`     | string           | No       | ID or path of the project. Required if `url` is not provided. |
| `url`            | string           | No       | GitLab URL of the project. Required if `project_id` is not provided. |
| `start_branch`   | string           | No       | Name of the branch to start the new branch from. Required when `branch` does not exist. |
| `start_sha`      | string           | No       | SHA of the commit to start a new branch from. Mutually exclusive with `start_branch`. |
| `start_project`  | string           | No       | Full path of the project to start the commit from. Must be the project itself or a project it was forked from. |

Each object in `actions` accepts the following fields:
