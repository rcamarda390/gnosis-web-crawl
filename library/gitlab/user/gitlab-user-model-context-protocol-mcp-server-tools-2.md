---
title: "GitLab MCP server tools: get_mcp_server_version"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab MCP server tools: get_mcp_server_version."
relates_to:
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools.md
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools-3.md
---

# GitLab MCP server tools

> Source: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab MCP server tools: get_mcp_server_version.

## get_mcp_server_version

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/200105) in GitLab 18.3.
- Changed from [beta](https://docs.gitlab.com/policy/development_stages_support.md#beta) to [generally available](https://docs.gitlab.com/policy/development_stages_support.md#generally-available) in GitLab 19.5.

This tool is part of the [meta](by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server.md) toolset.

Returns the current version of the GitLab MCP server.

Example:

```plaintext
What version of the GitLab MCP server am I connected to?
```

## get_project

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/250430) in GitLab 19.4.
- include parameter [introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/606643) in GitLab 19.6.

This tool is part of the [core](by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server.md) toolset.

Returns metadata for a single GitLab project: numeric ID, full path, default branch, visibility, and web URL.

| Parameter    | Type   | Required | Description |
|--------------|--------|----------|-------------|
| url        | string | No       | URL of the project. Provide exactly one of url or project_id. |
| project_id | string | No       | ID or full path of the project. Provide exactly one of url or project_id. |
| include    | array  | No       | Facet to include alongside the project, one per call: work_item_types. |

default_branch is null when the project has no repository yet.
To find a project you cannot name yet, use search with the projects scope.

The work_item_types facet lists the work item types available in the project.
Each type includes its global ID, name, icon, and the widget types enabled on it,
so you can avoid setting fields the type does not support when calling save_work_item.

Example:

```plaintext
What is the default branch of gitlab-org/gitlab?
```

## save_project

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/585569) in GitLab 19.6.

This tool is part of the [core](by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server.md) toolset.

Creates a new GitLab project in the specified namespace (group or user). If no namespace is
provided, the project is created in the authenticated user's personal namespace.

## save_project (cont. 1)

| Parameter              | Type             | Required | Description |
|------------------------|------------------|----------|-------------|
| name                 | string           | Yes      | Name of the project. |
| path                 | string           | No       | URL slug for the project. Defaults to a slugified name. |
| namespace_id         | integer          | No       | ID of the namespace (group or user) to create the project in. |
| namespace_path       | string           | No       | Full path of the namespace. Alternative to namespace_id; provide one or the other. |
| description          | string           | No       | Description of the project. |
| visibility           | string           | No       | Visibility level: private, internal, or public. Defaults to the instance's default project visibility. |
| initialize_with_readme | boolean        | No       | Create an initial README.md file. |
| default_branch       | string           | No       | Default branch name. Defaults to the instance default. |
| topics               | array of strings | No       | List of topics (tags) for the project. |
| template_name        | string           | No       | Name of a project template. For built-in templates (like rails, spring, express), use alone. For custom templates, use with use_custom_template. |
| template_project_id  | integer          | No       | Project ID of a custom template. Alternative to template_name. Use with use_custom_template. Premium and Ultimate only. |
| use_custom_template  | boolean          | No       | Use a custom project template. Requires template_name or template_project_id. Premium and Ultimate only. |
| group_with_project_templates_id | integer | No    | Group ID that serves as the template source for group-level templates. Optional for instance-level templates. Premium and Ultimate only. |

Example:

```plaintext
Create a new private project called "my-app" in the gitlab-org group
```
