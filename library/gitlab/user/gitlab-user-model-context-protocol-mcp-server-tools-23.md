---
title: "GitLab MCP server tools: get_commit"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab MCP server tools: get_commit."
relates_to:
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools.md
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools-22.md
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools-24.md
---

# GitLab MCP server tools

> Source: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab MCP server tools: get_commit.

## get_commit

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/605874) in GitLab 19.3.
- [Changed](https://gitlab.com/gitlab-org/gitlab/-/work_items/630771) to accept more than one include facet per call in GitLab 19.6.

This tool is part of the [repository](by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server.md) toolset.

Retrieves a single commit's metadata, and optionally its diff or notes.

| Parameter     | Type    | Required | Description |
|---------------|---------|----------|-------------|
| url         | string  | No       | URL of the GitLab commit. Required if project_id and commit_sha are not provided. |
| project_id  | string  | No       | ID or full path of the project. Required if url is not provided. |
| commit_sha  | string  | No       | Commit to look up. Accepts a full or short SHA, branch name, or tag name. Required if url is not provided. |
| include     | array   | No       | Associated facets to fetch inline. You can request diff, notes, or both in one call. Base metadata is always returned. |
| diff_detail | string  | No       | Level of detail in the commit diff. Applies only when include contains diff. Can be either stats or full_patch. Default is stats. |
| notes_after | string  | No       | Token to fetch the next page of notes. Applies only when include contains notes. |
| notes_first | integer | No       | Number of notes to return per page (maximum 100). Applies only when include contains notes. |

With diff_detail set to stats, the diff facet returns per-file and summary line counts.
With full_patch, it returns the patch text.

Example:

```plaintext
Show me commit abc123 in gitlab-org/gitlab with its diff stats
```

## list_commits

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/work_items/605875) in GitLab 19.4.

This tool is part of the [repository](by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server.md) toolset.

Lists the commits of a GitLab project, optionally filtered by ref, author, path, or date.
Returns compact commit metadata. To get the diff or notes of a single commit, use
get_commit.

| Parameter      | Type    | Required | Description |
|----------------|---------|----------|-------------|
| url          | string  | No       | GitLab URL of the project. Provide exactly one of url or project_id. |
| project_id   | string  | No       | ID or full path of the project. Provide exactly one of url or project_id. |
| ref_name     | string  | No       | Branch or tag to list commits from. Defaults to the default branch. |
| author       | string  | No       | Filters by commit author name or email. |
| path         | string  | No       | Returns only commits that touch this file path. |
| since        | string  | No       | Returns only commits with a committed date after this ISO 8601 date or time. |
| until        | string  | No       | Returns only commits with a committed date before this ISO 8601 date or time. |
| order        | string  | No       | Ordering strategy. Can be topo or date. Defaults to reverse chronological order. |
| first_parent | boolean | No       | Follows only the first parent of merge commits. |
| with_stats   | boolean | No       | Includes per-commit line-count stats (additions, deletions, and files changed). |
| after        | string  | No       | Cursor for forward pagination. Use endCursor from the previous response. |
| first        | integer | No       | Number of commits to return. Default is 20, maximum is 100. |

Each commit costs a Gitaly call when with_stats is true, so first defaults to 10
and must not exceed 10 when with_stats is set.

Example:

```plaintext
List commits to app/models in gitlab-org/gitlab since 2026-08-01 by Alex
```
