---
title: "GitLab MCP server tools: `list_commits`"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use GitLab MCP server tools: `list_commits`."
relates_to: ["gitlab-user-model-context-protocol-mcp-server-tools", "gitlab-user-model-context-protocol-mcp-server-tools-16", "gitlab-user-model-context-protocol-mcp-server-tools-18"]
---

# GitLab MCP server tools

> Source: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use GitLab MCP server tools: `list_commits`.

## `list_commits`

{{< history >}}

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/work_items/605875) in GitLab 19.4.

{{< /history >}}

Lists the commits of a GitLab project, optionally filtered by ref, author, path, or date.
Returns compact commit metadata. To get the diff or notes of a single commit, use
[`get_commit`](#get_commit).

| Parameter      | Type    | Required | Description |
|----------------|---------|----------|-------------|
| `url`          | string  | No       | GitLab URL of the project. Provide exactly one of `url` or `project_id`. |
| `project_id`   | string  | No       | ID or full path of the project. Provide exactly one of `url` or `project_id`. |
| `ref_name`     | string  | No       | Branch or tag to list commits from. Defaults to the default branch. |
| `author`       | string  | No       | Filters by commit author name or email. |
| `path`         | string  | No       | Returns only commits that touch this file path. |
| `since`        | string  | No       | Returns only commits with a committed date after this ISO 8601 date or time. |
| `until`        | string  | No       | Returns only commits with a committed date before this ISO 8601 date or time. |
| `order`        | string  | No       | Ordering strategy. Can be `topo` or `date`. Defaults to reverse chronological order. |
| `first_parent` | boolean | No       | Follows only the first parent of merge commits. |
| `with_stats`   | boolean | No       | Includes per-commit line-count stats (additions, deletions, and files changed). |
| `after`        | string  | No       | Cursor for forward pagination. Use `endCursor` from the previous response. |
| `first`        | integer | No       | Number of commits to return. Default is `20`, maximum is `100`. |

Each commit costs a Gitaly call when `with_stats` is `true`, so `first` defaults to `10`
and must not exceed `10` when `with_stats` is set.

Example:

```plaintext
List commits to app/models in gitlab-org/gitlab since 2026-08-01 by Alex
```

## `list_releases`

{{< history >}}

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/work_items/618494) in GitLab 19.4.

{{< /history >}}

Lists releases in a GitLab project, most recently released first.

| Parameter    | Type    | Required | Description |
|--------------|---------|----------|-------------|
| `url`        | string  | No       | GitLab URL of the project. Required if `project_id` is not provided. |
| `project_id` | string  | No       | ID or full path of the project. Required if `url` is not provided. |
| `page`       | integer | No       | Page number to retrieve. Default is `1`. |
| `per_page`   | integer | No       | Releases to return per page. Default is `20`, maximum is `100`. |
| `state`      | string  | No       | Filter by release state: `released`, `upcoming`, or `all`. Default is `released`. |

Provide exactly one of `url` or `project_id`.

Each entry returns release metadata only: `tag_name`, `name`, `released_at`, `upcoming`, and
`assets`. `assets` holds a `count` of the release's asset links and up to five of those `links`.
When a release has more than five, `count` reports the real total. Source archives are excluded,
because they are derivable from the tag.

The response also carries a `metadata` object with `page`, `per_page`, and `has_more`. Use
`has_more` to decide whether to request the next page.

Release notes are intentionally not returned in this response.

A release with a future `released_at` is scheduled rather than published, and sorts ahead of
published releases. Use `state` to control which you get. Scheduled releases carry `upcoming` set
to `true`.

To read the commit a release is built on, pass its `tag_name` to the `get_commit` tool. To
download an asset, use the `url` from `assets.links`.

Example:

```plaintext
List the most recent releases for project gitlab-org/gitlab
```
