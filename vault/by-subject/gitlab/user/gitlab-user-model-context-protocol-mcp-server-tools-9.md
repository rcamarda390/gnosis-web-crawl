---
title: "GitLab MCP server tools: `list_merge_requests`"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use GitLab MCP server tools: `list_merge_requests`."
relates_to: ["gitlab-user-model-context-protocol-mcp-server-tools", "gitlab-user-model-context-protocol-mcp-server-tools-8", "gitlab-user-model-context-protocol-mcp-server-tools-10"]
---

# GitLab MCP server tools

> Source: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use GitLab MCP server tools: `list_merge_requests`.

## `list_merge_requests`

{{< history >}}

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/246413) in GitLab 19.3.
- `group_id` parameter and group scope [added](https://gitlab.com/gitlab-org/gitlab/-/work_items/606934) in GitLab 19.4.

{{< /history >}}

Lists or searches merge requests in a GitLab project or group, returning compact merge request metadata.
Group scope always includes merge requests from every project in the group and its subgroups, but excludes
merge requests from archived projects.
A group result also includes the owning project path of each merge request, for use with `get_merge_request`.

## `list_merge_requests` (cont. 1)

| Parameter           | Type    | Required | Description |
|---------------------|---------|----------|-------------|
| `url`               | string  | No       | GitLab URL of the project or group. Provide exactly one of `url`, `project_id`, or `group_id`. |
| `project_id`        | string  | No       | ID or full path of the project. Provide exactly one of `url`, `project_id`, or `group_id`. |
| `group_id`          | string  | No       | ID or full path of the group. Provide exactly one of `url`, `project_id`, or `group_id`. |
| `author_username`   | string  | No       | Filter by the username of the merge request author. |
| `assignee_username` | string  | No       | Filter by the username of an assignee. |
| `reviewer_username` | string  | No       | Filter by the username of a reviewer. |
| `state`             | string  | No       | Filter by state. One of `opened`, `closed`, `merged`, `locked`, or `all`. Omit to include any state. |
| `scope`             | string  | No       | Filter relative to the authenticated user. One of `created_by_me`, `assigned_to_me`, or `review_requested`. An explicit username wins for that field. |
| `milestone`         | string  | No       | Filter by the title of the milestone. |
| `labels`            | string  | No       | Comma-separated list of label names. Only merge requests with all of these labels are returned. |
| `search`            | string  | No       | Search query matched against merge request title and description. |
| `after`             | string  | No       | Cursor for forward pagination. |
| `first`             | integer | No       | Number of merge requests to return for forward pagination. Default is 20, maximum is 100. |

## `list_merge_requests` (cont. 2)

To retrieve a single merge request in full detail, use `get_merge_request`. To get its commits, use
`get_merge_request` with `include: ["commits"]`. For diffs or notes, use `include: ["diffs"]`
or `include: ["notes"]`. To get patch text, also set `detail` to `full_patch`. For full-text search
across resource types, use `search`.

Example:

```plaintext
List my open merge requests in gitlab-org/gitlab
```

## `get_merge_request_commits`

{{< history >}}

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/203055) in GitLab 18.4.
- [Unlisted](https://gitlab.com/gitlab-org/gitlab/-/work_items/622712) in GitLab 19.5. Superseded by [`get_merge_request`](#get_merge_request) with `include: ["commits"]`.

{{< /history >}}

Superseded by [`get_merge_request`](#get_merge_request) with `include: ["commits"]`. This tool no
longer appears in `tools/list` but remains callable while callers migrate.

Retrieves the list of commits in a specific GitLab merge request.

| Parameter           | Type    | Required | Description |
|---------------------|---------|----------|-------------|
| `id`                | string  | Yes      | ID or full path of the project. |
| `merge_request_iid` | integer | Yes      | Internal ID of the merge request. |
| `per_page`          | integer | No       | Number of commits per page. |
| `page`              | integer | No       | Current page number. |

Example:

```plaintext
Show me all commits in merge request 42 from project 123
```
