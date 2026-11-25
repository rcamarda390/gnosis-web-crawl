---
title: "GitLab MCP server tools: get_repository_file"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab MCP server tools: get_repository_file."
relates_to:
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools.md
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools-21.md
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools-23.md
---

# GitLab MCP server tools

> Source: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab MCP server tools: get_repository_file.

## get_repository_file

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/248744) in GitLab 19.3.
- Maximum response content [changed](https://gitlab.com/gitlab-org/gitlab/-/work_items/633042) from 1 MiB to 32 KiB in GitLab 19.6.
- line_byte_offset parameter [introduced](https://gitlab.com/gitlab-org/gitlab/-/work_items/633042) in GitLab 19.6.

This tool is part of the [repository](by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server.md) toolset.

Retrieves the contents of a single file from a repository at a specific ref.

Content comes from the repository, not from your local filesystem.
The file is returned as committed at ref, so uncommitted changes in a local checkout are not included.

| Parameter    | Type    | Required | Description |
|--------------|---------|----------|-------------|
| url        | string  | No       | URL of the file, for example https://gitlab.example.com/my-group/my-project/-/blob/main/app/models/user.rb. Provide this, or project_id, file_path, and ref. |
| project_id | string  | No       | ID or full path of the project. Required if url is not provided. If url is also provided, both must refer to the same project. |
| file_path  | string  | No       | Path of the file relative to the repository root. Required if url is not provided. |
| ref        | string  | No       | Branch name, tag name, or commit SHA. Use HEAD for the default branch. Required if url is not provided. |
| offset     | integer | No       | Zero-indexed line to start reading from. Default is 0. |
| limit      | integer | No       | Maximum number of lines to return. Default is 500. Maximum is 2000. |
| line_byte_offset | integer | No | Byte position in the line at offset where the response starts. Use the value from system_instruction after a long line is cut. |

The response contains a metadata object with total_lines, returned_lines, truncated, and size_bytes.
When the response covers only part of the file, system_instruction states the offset to use in the next call.

## get_repository_file (cont. 1)

Each response returns at most 32 KiB of file content.
When a line is longer than 32 KiB, the response ends partway through the line,
and system_instruction states the offset and line_byte_offset to use for the rest of the line.

This tool returns text only.
Binary files and files stored in Git LFS return an error.
Files that a project excludes from GitLab Duo context also return an error.

Example:

```plaintext
Show me app/models/user.rb from the main branch of my-group/my-project
```

## list_repository_tree

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/work_items/605873) in GitLab 19.4.

This tool is part of the [repository](by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server.md) toolset.

Lists the files and directories in a GitLab repository at a given path and ref.
Returns entry metadata only, never file contents. To read the contents of a file,
use get_repository_file.

| Parameter    | Type    | Required | Description |
|--------------|---------|----------|-------------|
| url        | string  | No       | GitLab URL of the project. Provide exactly one of url or project_id. |
| project_id | string  | No       | ID or full path of the project. Provide exactly one of url or project_id. |
| path       | string  | No       | Path of the directory to list, relative to the repository root. Defaults to the root. |
| ref        | string  | No       | Branch name, tag name, or commit SHA. Defaults to the default branch. |
| recursive  | boolean | No       | Lists entries of all subdirectories recursively. Default is false. |
| after      | string  | No       | Cursor for forward pagination. Use endCursor from the previous response. |

Each call returns up to 100 entries. When pageInfo.hasNextPage is true, pass
pageInfo.endCursor as after to fetch the next page.

Example:

```plaintext
List the files under app/services in gitlab-org/gitlab on the default branch
```
