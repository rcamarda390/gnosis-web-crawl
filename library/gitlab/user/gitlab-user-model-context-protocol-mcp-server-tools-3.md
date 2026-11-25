---
title: "GitLab MCP server tools: add_commit"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab MCP server tools: add_commit."
relates_to:
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools.md
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools-2.md
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools-4.md
---

# GitLab MCP server tools

> Source: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab MCP server tools: add_commit.

## add_commit

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/work_items/605876) in GitLab 19.3.
- start_sha and start_project parameters [introduced](https://gitlab.com/gitlab-org/gitlab/-/work_items/621972) in GitLab 19.4.

This tool is part of the [repository](by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server.md) toolset.

Adds a commit with one or more file actions to a branch in a single call.

| Parameter        | Type             | Required | Description |
|------------------|------------------|----------|-------------|
| commit_message | string           | Yes      | Commit message. |
| actions        | array of objects | Yes      | File actions to commit as a single batch. |
| branch         | string           | Yes      | Name of the branch to commit into. |
| project_id     | string           | No       | ID or path of the project. Required if url is not provided. |
| url            | string           | No       | GitLab URL of the project. Required if project_id is not provided. |
| start_branch   | string           | No       | Name of the branch to start the new branch from. Required when branch does not exist. |
| start_sha      | string           | No       | SHA of the commit to start a new branch from. Mutually exclusive with start_branch. |
| start_project  | string           | No       | Full path of the project to start the commit from. Must be the project itself or a project it was forked from. |

Each object in actions accepts the following fields:

## add_commit (cont. 1)

| Field              | Type    | Required | Description |
|--------------------|---------|----------|-------------|
| action           | string  | Yes      | The action to perform: create, update, delete, move, or chmod. |
| file_path        | string  | Yes      | Full path to the file. |
| content          | string  | No       | File content. Used by create, update, and move. Mutually exclusive with old_str and new_str. |
| old_str          | string  | No       | Existing text to replace in an update action. Requires new_str. |
| new_str          | string  | No       | Replacement text for old_str in an update action. |
| previous_path    | string  | No       | Original file path. Required for move. |
| encoding         | string  | No       | Encoding of content: text or base64. Default is text. |
| last_commit_id   | string  | No       | Last known commit ID for the file, used for optimistic concurrency. |
| execute_filemode | boolean | No       | Whether the file is executable. Required for chmod. |

Partial edits replace exactly one occurrence of old_str. If it occurs more than once, provide more surrounding
context. Partial edits read the complete file on the server, so they are not supported for files larger than 10 MiB.
For larger files, commit the full file content instead.

Partial edits are not supported for binary files or for files stored in LFS.

Example:

```plaintext
In project gitlab-org/gitlab, create README.md on branch "docs-update"
with the content "# New title" and commit message "Add README"
```
