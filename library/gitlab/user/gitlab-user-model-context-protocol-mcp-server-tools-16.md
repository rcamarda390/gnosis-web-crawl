---
title: "GitLab MCP server tools: get_merge_request_notes"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab MCP server tools: get_merge_request_notes."
relates_to:
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools.md
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools-15.md
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools-17.md
---

# GitLab MCP server tools

> Source: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab MCP server tools: get_merge_request_notes.

## get_merge_request_notes

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/597494) in GitLab 19.2.
- [Unlisted](https://gitlab.com/gitlab-org/gitlab/-/work_items/622712) in GitLab 19.5. Superseded by the notes facet of get_merge_request.
- [Changed](https://gitlab.com/gitlab-org/gitlab/-/work_items/640199) to return the suggestions on each note in GitLab 19.7.

This tool is part of the [merge_requests](by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server.md) toolset.

Superseded by get_merge_request with include: ["notes"]. This tool no
longer appears in tools/list but remains callable while callers migrate.

Retrieves the notes (comments and system notes) for a specific GitLab merge request.

| Parameter           | Type    | Required | Description                                                                                    |
|---------------------|---------|----------|--------------------------------------------------------------------------------------------------|
| url               | string  | No       | URL of the GitLab merge request. Required if project_id and merge_request_iid are missing.   |
| project_id        | string  | No       | ID or full path of the project. Required if url is missing.                                  |
| merge_request_iid | integer | No       | Internal ID of the merge request. Required if url is missing.                                |
| after             | string  | No       | Cursor for forward pagination.                                                                 |
| before            | string  | No       | Cursor for backward pagination.                                                                |
| first             | integer | No       | Number of notes to return for forward pagination.                                              |
| last              | integer | No       | Number of notes to return for backward pagination.                                             |

## get_merge_request_notes (cont. 1)

Each returned note includes its discussion ID, so related notes can be grouped into threads.
Each note also lists up to 20 of its suggestions. Each suggestion has a numeric id, toContent
(the suggested text), and applied (whether the suggestion is applied).

Example:

```plaintext
Show me all comments on merge request 5 in project gitlab-org/gitlab
```

## save_merge_request_review

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/work_items/605881) in GitLab 19.4.
- update_note method [introduced](https://gitlab.com/gitlab-org/gitlab/-/work_items/592244) in GitLab 19.6.

This tool is part of the [merge_requests](by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server.md) toolset.

Writes merge request review artifacts as the authenticated user. Each call performs
exactly one operation, selected with the method parameter:

| Method               | Action |
|----------------------|--------|
| create_note        | Adds a top-level comment. |
| reply_discussion   | Replies in an existing discussion. |
| create_diff_note   | Comments on a specific diff line. |
| resolve_discussion | Resolves or unresolves a discussion. |
| update_note        | Replaces the text of a note on the merge request. You must be the note author or have at least the Maintainer role. |
| submit_review      | Posts multiple diff comments and an optional summary in one call. |
| post_duo_review    | Asks GitLab Duo to review the merge request. Requires GitLab Duo Code Review. |
| approve            | Approves the merge request. Already-approved calls succeed with status already_approved. |
| unapprove          | Removes your approval. Calls without a prior approval succeed with status not_approved. |

Responses from post_duo_review, approve, and unapprove include the merge request's
current diff_head_sha, so you can tell whether a standing approval or review still covers
the latest commits.
