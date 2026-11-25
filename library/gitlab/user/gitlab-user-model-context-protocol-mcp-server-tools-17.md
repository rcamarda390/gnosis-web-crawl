---
title: "GitLab MCP server tools: save_merge_request_review (cont. 1)"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab MCP server tools: save_merge_request_review (cont. 1)."
relates_to:
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools.md
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools-16.md
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools-18.md
---

# GitLab MCP server tools

> Source: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab MCP server tools: save_merge_request_review (cont. 1).

## save_merge_request_review (cont. 1)

| Parameter           | Type    | Required | Description |
|---------------------|---------|----------|-------------|
| url               | string  | No       | URL of the GitLab merge request, or a comment link ending in #note_<id>. Required if project_id and merge_request_iid are missing. |
| project_id        | string  | No       | ID or path of the project. Required if url is missing. |
| merge_request_iid | integer | No       | Internal ID of the merge request. Required if url is missing. |
| method            | string  | Yes      | The operation to perform. Parameters that belong to a different method are rejected. |
| body              | string  | No       | Note text. Required for create_note, reply_discussion, create_diff_note, and update_note. Lines cannot start with / to avoid triggering quick actions (for example, /merge). |
| discussion_id     | string  | No       | Discussion to act on. Required for reply_discussion and resolve_discussion. Accepts a global ID or a bare discussion ID. |
| note_id           | integer | No | Note to act on. Required for update_note unless url includes the comment anchor (#note_<id>). Accepts the integer note ID returned by create_note. To edit a note found with get_merge_request and include: ["notes"], pass its webUrl as url. The note must belong to the specified merge request. Comments on the merge request's commits are not supported. |
| internal          | boolean | No       | For create_note, marks the note as internal. |
| resolved          | boolean | No       | For resolve_discussion: true resolves, false unresolves. Required for that method. |
| old_path          | string  | No       | For create_diff_note, the file path before the change. Provide old_path or new_path, or both. |
| new_path          | string  | No       | For create_diff_note, the file path after the change. |

## save_merge_request_review (cont. 2)

| Parameter           | Type    | Required | Description |
|---------------------|---------|----------|-------------|
| old_line          | integer | No       | For create_diff_note, the line number in the old version. Provide old_line or new_line, or both. |
| new_line          | integer | No       | For create_diff_note, the line number in the new version. |
| comments          | array   | No       | For submit_review, 1-20 diff comments. Each entry takes file and body (required), and old_line, new_line, and suggestion (optional). Required for that method. file is the post-change path; for renamed files, use create_diff_note instead. |
| verdict           | string  | No       | For submit_review, an overall verdict prefixed to the summary note. |
| summary           | string  | No       | For submit_review, a summary note posted after the diff comments. |
| summary_internal  | boolean | No       | For submit_review, marks the summary note as internal. |
| sha               | string  | No       | For approve, a head SHA guard. When given and it no longer matches the merge request head, or the diff changed since a version with that head, the approval is refused. Pass the full 40-character diff_head_sha returned by get_merge_request. |

Example:

```plaintext
Review merge request 42 in project gitlab-org/gitlab and leave your findings as diff comments with a summary
```
