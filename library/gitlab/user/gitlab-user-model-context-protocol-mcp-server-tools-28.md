---
title: "GitLab MCP server tools: get_pages_content"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab MCP server tools: get_pages_content."
relates_to:
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools.md
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools-27.md
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools-29.md
---

# GitLab MCP server tools

> Source: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab MCP server tools: get_pages_content.

## get_pages_content

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/work_items/617718) in GitLab 19.6.

This tool is part of the [core](by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server.md) toolset.

Reads the content published at a GitLab Pages URL as text. The tool resolves the URL against the
Pages sites of your GitLab instance and reads the file from the current deployment, so you get what
visitors see rather than the repository source. You can read private Pages sites that you have
permission to view.

| Parameter     | Type    | Required | Description |
|---------------|---------|----------|-------------|
| url         | string  | Yes      | GitLab Pages URL to read, for example https://mygroup.gitlab.io/myproject/docs/. |
| byte_offset | integer | No       | Byte offset to start reading the file from. Default is 0. Maximum is 20971520 (20 MB). |
| byte_limit  | integer | No       | Maximum number of bytes to return. Default and maximum is 1048576 (1 MB). |

The URL must point to a site served by GitLab Pages on your instance: a namespace domain, a unique
domain, or a verified custom domain. Other hosts are not fetched.

A URL that ends in / reads the index.html file of that directory.
When no directory has that name, it reads the .html file of the same name.

A URL without a file extension reads the index.html file of the directory with that name if the
directory exists, and otherwise falls back to the .html file of the same name, matching how
GitLab Pages serves the site.

The response carries the path of the file inside the deployment, its content_type, and the
project_id of the project that publishes the site, only when you can view the project.
When the file is longer than byte_limit, the
response reports the total size and tells you the byte_offset to use for the next window. Binary
files, such as images, are not returned.

Example:

```plaintext
Read https://mygroup.gitlab.io/myproject/docs/api/ and summarize the authentication section
```

## list_pipelines

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/work_items/605854) in GitLab 19.3.

This tool is part of the [ci](by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server.md) toolset.

Lists pipelines in a GitLab project, with optional filters.

| Parameter        | Type    | Required | Description |
|------------------|---------|----------|-------------|
| id             | string  | Yes      | ID or full path of the project. |
| ref            | string  | No       | Branch or tag name. Filters pipelines by ref. |
| status         | string  | No       | Filters pipelines by status (for example, running, success, failed). |
| source         | string  | No       | Filters pipelines by source (for example, push, web, schedule). |
| created_after  | string  | No       | Returns pipelines created after the specified datetime (ISO 8601 format). |
| created_before | string  | No       | Returns pipelines created before the specified datetime (ISO 8601 format). |
| order_by       | string  | No       | Orders pipelines by id, status, ref, updated_at, or user_id. Default is id. |
| sort           | string  | No       | Sort direction, asc or desc. Default is desc. |
| page           | integer | No       | Current page number. Default is 1. |
| per_page       | integer | No       | Number of items per page. Default is 20. |

Child pipelines are excluded from the results by default. To return only child pipelines, set source to parent_pipeline.

The default order (id, desc) returns pipelines with the highest ID first. ID order usually matches creation order, but the two aren't guaranteed to agree. Use created_after or created_before to filter by an explicit time boundary. A caller can page through results and stop at the first pipeline outside its target range.

Example:

```plaintext
List all failed pipelines on the main branch for project gitlab-org/gitlab
```
