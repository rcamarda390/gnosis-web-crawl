---
title: "GitLab MCP server tools: get_merge_request_diffs"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab MCP server tools: get_merge_request_diffs."
relates_to:
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools.md
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools-13.md
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools-15.md
---

# GitLab MCP server tools

> Source: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab MCP server tools: get_merge_request_diffs.

## get_merge_request_diffs

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/203055) in GitLab 18.4.
- [Unlisted](https://gitlab.com/gitlab-org/gitlab/-/work_items/622712) in GitLab 19.5. Superseded by get_merge_request with include: ["diffs"].

This tool is part of the [merge_requests](by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server.md) toolset.

Superseded by get_merge_request with include: ["diffs"]. For raw patch text,
also pass detail: full_patch. This tool no longer appears in tools/list but remains callable
while callers migrate.

Retrieves the diffs for a specific GitLab merge request.

| Parameter           | Type    | Required | Description |
|---------------------|---------|----------|-------------|
| id                | string  | Yes      | ID or full path of the project. |
| merge_request_iid | integer | Yes      | Internal ID of the merge request. |
| per_page          | integer | No       | Number of diffs per page. |
| page              | integer | No       | Current page number. |

Example:

```plaintext
What files were changed in merge request 25 in the gitlab project?
```

## get_merge_request_pipelines

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/203055) in GitLab 18.4.
- [Unlisted](https://gitlab.com/gitlab-org/gitlab/-/work_items/622712) in GitLab 19.5. Superseded by get_merge_request with include: ["pipelines"].

This tool is part of the [merge_requests](by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server.md) toolset.

Superseded by get_merge_request with include: ["pipelines"]. This tool no
longer appears in tools/list but remains callable while callers migrate.

Retrieves the pipelines for a specific GitLab merge request.

| Parameter           | Type    | Required | Description |
|---------------------|---------|----------|-------------|
| id                | string  | Yes      | ID or full path of the project. |
| merge_request_iid | integer | Yes      | Internal ID of the merge request. |

Example:

```plaintext
Show me all pipelines for merge request 42 in project gitlab-org/gitlab
```

## get_merge_request_conflicts

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/221941) in GitLab 18.10.
- [Unlisted](https://gitlab.com/gitlab-org/gitlab/-/work_items/622712) in GitLab 19.5. Superseded by get_merge_request with include: ["conflicts"].

This tool is part of the [merge_requests](by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server.md) toolset.

Superseded by get_merge_request with include: ["conflicts"], which
returns the same conflicts as structured conflictFiles entries with separate ourPath and
theirPath fields, instead of the plain text below. This tool no longer appears in
tools/list but remains callable while callers migrate.

Retrieves the merge conflict content for a merge request that cannot be merged.
Returns the raw Git conflict markers (<<<<<<<, =======, and >>>>>>>) exactly as they
appear in the conflicted files. Each file's content is grouped under a # File: heading.
For renamed files, the heading shows the path in each branch.

| Parameter           | Type    | Required | Description |
|---------------------|---------|----------|-------------|
| project_id        | string  | Yes      | ID or full path of the project (for example, gitlab-org/gitlab). |
| merge_request_iid | integer | Yes      | Internal ID of the merge request. |

You must have permission to push to the source branch of the merge request.
The tool returns an error when the merge request has no conflicts, when its mergeability
has not been checked yet, or when a branch or diff ref is missing.

Example:

```plaintext
Show the conflicts for merge request 42 in project gitlab-org/gitlab
```
