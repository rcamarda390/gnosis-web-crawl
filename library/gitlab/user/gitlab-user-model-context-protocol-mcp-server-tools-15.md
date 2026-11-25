---
title: "GitLab MCP server tools: save_note"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab MCP server tools: save_note."
relates_to:
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools.md
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools-14.md
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools-16.md
---

# GitLab MCP server tools

> Source: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab MCP server tools: save_note.

## save_note

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/241114) in GitLab 19.2.
- [Replaced](https://gitlab.com/gitlab-org/gitlab/-/work_items/605848) create_merge_request_note and create_workitem_note tools in GitLab 19.4. Both original tool names continue to work as aliases.
- method and resolved parameters [added](https://gitlab.com/gitlab-org/gitlab/-/work_items/617756) in GitLab 19.5. body is no longer required for every call.

This tool is part of the [core](by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server.md) toolset.

Adds a comment to a GitLab merge request or work item, replies to an existing discussion thread,
or resolves or unresolves a discussion thread, as the authenticated user.

## save_note (cont. 1)

| Parameter           | Type    | Required | Description |
|---------------------|---------|----------|-------------|
| url               | string  | No       | URL of the merge request or work item. The URL determines the target type. |
| project_id        | string  | No       | ID or path of the project. Required with merge_request_iid, and with work_item_iid for project-level work items. |
| group_id          | string  | No       | ID or path of the group. Required with work_item_iid for group-level work items. |
| merge_request_iid | integer | No       | Internal ID of the merge request. Provide with project_id. Mutually exclusive with work_item_iid. |
| work_item_iid     | integer | No       | Internal ID of the work item. Provide with project_id or group_id. Mutually exclusive with merge_request_iid. |
| method            | string  | No       | The write operation to perform: create_note, reply_discussion, or resolve_discussion[^resolve-discussion]. Defaults to create_note, or to reply_discussion when discussion_id is given. Fill only the parameters listed for the chosen method; other parameters are rejected. |
| body              | string  | No       | Content of the note. Required for create_note and reply_discussion. Lines cannot start with / to avoid triggering quick actions (for example, /merge). |
| internal          | boolean | No       | Marks the note as internal (visible only to members with at least the Reporter role). Default is false. |
| discussion_id     | string  | No       | Discussion to reply to (reply_discussion) or to resolve or unresolve (resolve_discussion). Accepts the global ID (in the format gid://gitlab/Discussion/<id>) or the bare <id>. If missing, creates a new top-level note. |
| resolved          | boolean | No       | true resolves the discussion, false unresolves it. Required for resolve_discussion. |

## save_note (cont. 2)

[^resolve-discussion]: For resolve_discussion, the tool returns the method, the discussion_id as a global ID,
the new resolved state, and the web_url of the first note in the thread.

Examples:

- Comment on a merge request:

  ```plaintext
  Reply "Thanks, fixed in the latest push" to merge request 42 in project gitlab-org/gitlab
  ```

- Comment on a work item:

  ```plaintext
  Add a comment "This looks good to me" to work item 42 in project gitlab-org/gitlab
  ```

- Resolve a discussion on a work item:

  ```plaintext
  Resolve the open discussion about the acceptance criteria on work item 42 in project gitlab-org/gitlab
  ```
