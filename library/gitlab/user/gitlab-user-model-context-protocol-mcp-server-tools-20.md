---
title: "GitLab MCP server tools: accept_merge_request"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab MCP server tools: accept_merge_request."
relates_to:
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools.md
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools-19.md
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools-21.md
---

# GitLab MCP server tools

> Source: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab MCP server tools: accept_merge_request.

## accept_merge_request

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/work_items/617968) in GitLab 19.4.

This tool is part of the [merge_requests](by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server.md) toolset.

Merges a merge request, or schedules it to merge automatically. Without strategy, the merge
starts immediately and completes asynchronously. With strategy, auto-merge is armed and the
merge request merges once its checks pass. To approve a merge request instead, use the
save_merge_request_review tool.

Calls against a merge request that is already merged succeed with status already_merged,
and calls with a strategy against a merge request that is already scheduled succeed with
status already_scheduled.

| Parameter                     | Type    | Required | Description |
|-------------------------------|---------|----------|-------------|
| url                         | string  | No       | GitLab URL of the merge request. Provide this, or project_id and merge_request_iid. |
| project_id                  | string  | No       | ID or path of the project. Required if url is missing. |
| merge_request_iid           | integer | No       | Internal ID of the merge request. Required if url is missing. |
| sha                         | string  | Yes      | Head SHA guard. When it no longer matches the merge request head, the merge is refused. Pass the diff_head_sha returned by get_merge_request. |
| strategy                    | string  | No       | Auto-merge strategy, for example merge_when_checks_pass. When given, arms auto-merge instead of merging immediately. |
| squash                      | boolean | No       | Squash the commits into a single commit on merge. |
| commit_message              | string  | No       | Custom merge commit message. |
| squash_commit_message       | string  | No       | Custom squash commit message. Applies when squash is true. |
| should_remove_source_branch | boolean | No       | Remove the source branch after merging. |

Example:

## accept_merge_request (cont. 1)

```plaintext
Merge merge request 42 in project gitlab-org/gitlab once its checks pass, and remove the source branch
```

## apply_suggestion

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/work_items/640199) in GitLab 19.7.

Prerequisites:

- You must have permission to push to the source branch of the merge request.

This tool is part of the [merge_requests](by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server.md) toolset.

Applies a code review suggestion as a commit on the source branch of its merge request.

To get the ID of a suggestion, use get_merge_request with include set to notes or discussions.
Each note lists up to 20 of its suggestions with their IDs.

The response contains the suggestion with the following fields:

- id
- from_line
- to_line
- appliable
- applied
- from_content
- to_content

The call fails with one of the following statuses:

- 404 when the suggestion doesn't exist.
- 403 when you don't have permission to apply the suggestion, or when the suggestion
  is on a file that the project excludes from GitLab Duo context.
- 400 when the suggestion can't be applied, for example because the line changed in
  a more recent version of the merge request.

| Parameter        | Type    | Required | Description |
|------------------|---------|----------|-------------|
| id             | integer | Yes      | ID of the suggestion. |
| commit_message | string  | No       | Custom commit message. Replaces the generated message or the project's [commit message for applied suggestions](https://docs.gitlab.com/user/project/merge_requests/reviews/suggestions.md#configure-the-commit-message-for-applied-suggestions). |

Example:

```plaintext
Apply suggestion 123
```
