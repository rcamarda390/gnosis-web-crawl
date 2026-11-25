---
title: "GitLab MCP server tools: add_branch"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab MCP server tools: add_branch."
relates_to:
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools.md
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools-20.md
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools-22.md
---

# GitLab MCP server tools

> Source: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab MCP server tools: add_branch.

## add_branch

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/work_items/605877) in GitLab 19.3. create_branch is also accepted as an alias.

This tool is part of the [repository](by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server.md) toolset.

Adds a branch to a GitLab project from a source ref.

| Parameter    | Type   | Required | Description |
|--------------|--------|----------|-------------|
| url        | string | No       | GitLab URL of the project. Provide this, or project_id. |
| project_id | string | No       | ID or path of the project. Required if url is not provided. |
| branch     | string | Yes      | Name of the new branch. |
| ref        | string | Yes      | Branch name or commit SHA to create the new branch from. |

Example:

```plaintext
Create a branch named feature/x from main in project gitlab-org/gitlab
```

## fork_repository

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/work_items/597680) in GitLab 19.4.

This tool is part of the [repository](by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server.md) toolset.

Forks a GitLab project into a namespace.

The fork is created asynchronously. The response contains the new project attributes, including
an import_status field, such as scheduled, that shows fork progress.

The call fails due to reasons based on the following statuses:

- 409 status when the namespace already has a fork of the project.
- 404 status when the project or namespace doesn't exist, or you don't have
permission to fork the project.

| Parameter        | Type    | Required | Description |
|------------------|---------|----------|-------------|
| id             | string  | Yes      | ID or full path of the project. |
| namespace_id   | integer | No       | ID of the namespace to fork the project into. |
| namespace_path | string  | No       | Path of the namespace to fork the project into. |
| name           | string  | No       | Name to assign to the fork. |
| path           | string  | No       | Path to assign to the fork. |
| description    | string  | No       | Description to assign to the fork. |
| visibility     | string  | No       | Visibility of the fork. |

Example:

```plaintext
Fork gitlab-org/gitlab-test into my personal namespace
```

## list_branches

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/work_items/605849) in GitLab 19.4.

This tool is part of the [repository](by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server.md) toolset.

Lists the branches of a GitLab project, optionally filtered by name.

| Parameter  | Type    | Required | Description |
|------------|---------|----------|-------------|
| id       | string  | Yes      | ID or full path of the project. |
| search   | string  | No       | Filters branches by name. |
| page     | integer | No       | Current page number. Default is 1. |
| per_page | integer | No       | Number of items per page. Default is 20. |

Example:

```plaintext
List branches in gitlab-org/gitlab whose names contain "release"
```
