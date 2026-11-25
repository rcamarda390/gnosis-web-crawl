---
title: "GitLab MCP server tools: list_releases"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab MCP server tools: list_releases."
relates_to:
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools.md
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools-23.md
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools-25.md
---

# GitLab MCP server tools

> Source: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab MCP server tools: list_releases.

## list_releases

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/work_items/618494) in GitLab 19.4.

This tool is part of the [repository](by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server.md) toolset.

Lists releases in a GitLab project, most recently released first.

| Parameter    | Type    | Required | Description |
|--------------|---------|----------|-------------|
| url        | string  | No       | GitLab URL of the project. Required if project_id is not provided. |
| project_id | string  | No       | ID or full path of the project. Required if url is not provided. |
| page       | integer | No       | Page number to retrieve. Default is 1. |
| per_page   | integer | No       | Releases to return per page. Default is 20, maximum is 100. |
| state      | string  | No       | Filter by release state: released, upcoming, or all. Default is released. |

Provide exactly one of url or project_id.

Each entry returns release metadata only: tag_name, name, released_at, upcoming, and
assets. assets holds a count of the release's asset links and up to five of those links.
When a release has more than five, count reports the real total. Source archives are excluded,
because they are derivable from the tag.

The response also carries a metadata object with page, per_page, and has_more. Use
has_more to decide whether to request the next page.

Release notes are intentionally not returned in this response.

A release with a future released_at is scheduled rather than published, and sorts ahead of
published releases. Use state to control which you get. Scheduled releases carry upcoming set
to true.

To read the commit a release is built on, pass its tag_name to the get_commit tool. To
download an asset, use the url from assets.links.

Example:

```plaintext
List the most recent releases for project gitlab-org/gitlab
```

## list_tags

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/work_items/618493) in GitLab 19.4.

This tool is part of the [repository](by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server.md) toolset.

Lists tags in a GitLab project, most recently updated first. If search matches a tag name
exactly, GitLab lists that tag first.

| Parameter    | Type    | Required | Description |
|--------------|---------|----------|-------------|
| url        | string  | No       | GitLab URL of the project. Required if project_id is not provided. |
| project_id | string  | No       | ID or full path of the project. Required if url is not provided. |
| search     | string  | No       | Filter tags by name. Supports ^ to anchor the start, $ to anchor the end, and * as a wildcard. |
| first      | integer | No       | Number of tags to return. Default is 20, maximum is 100. |
| after      | string  | No       | Cursor for forward pagination. Use metadata.end_cursor from the previous response. |

Provide exactly one of url or project_id.

Each entry returns name and commit, where commit holds the tag's tip commit sha and
title. commit is null for a tag that points at something other than a commit.

Tag messages are intentionally not returned in this response.

The response also carries a metadata object with has_next_page and end_cursor. When
has_next_page is true, pass end_cursor as after to fetch the next page.

To read the full commit a tag points at, use the get_commit tool.

Example:

```plaintext
List the most recent tags for the gitlab-org/gitlab project
```
