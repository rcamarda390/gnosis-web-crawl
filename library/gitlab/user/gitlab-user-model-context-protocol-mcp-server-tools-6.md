---
title: "GitLab MCP server tools: get_merge_request"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab MCP server tools: get_merge_request."
relates_to:
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools.md
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools-5.md
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools-7.md
---

# GitLab MCP server tools

> Source: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab MCP server tools: get_merge_request.

## get_merge_request

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/201838) in GitLab 18.4.
- [Changed](https://gitlab.com/gitlab-org/gitlab/-/issues/605878) to accept url and return associated data facets in GitLab 19.3.
- [Changed](https://gitlab.com/gitlab-org/gitlab/-/work_items/630771) to accept more than one include facet per call in GitLab 19.6.
- [Changed](https://gitlab.com/gitlab-org/gitlab/-/work_items/639870) to return reviewers, labels, diffHeadSha, and detailedMergeStatus in the base response, in GitLab 19.7.
- [Changed](https://gitlab.com/gitlab-org/gitlab/-/work_items/640199) to return the suggestions on each note in GitLab 19.7.

This tool is part of the [merge_requests](by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server.md) toolset.

Retrieves a merge request and, optionally, its diffs, commits, notes, pipelines, discussions, approvals, or
conflicts.
The base response includes reviewers, labels, diffHeadSha, and detailedMergeStatus.
Labels retain the raw GraphQL connection shape, with nodes containing each label's id
and title. In contrast, list_merge_requests returns labels as a flat list of titles.
Additional associated data is returned when you request it with the include parameter.

## get_merge_request (cont. 1)

| Parameter           | Type    | Required | Description |
|---------------------|---------|----------|-------------|
| url               | string  | No       | GitLab URL of the merge request. Provide this, or project_id and merge_request_iid. |
| project_id        | string  | No       | ID or full path of the project. Required if url is missing. |
| merge_request_iid | integer | No       | Internal ID of the merge request. Required if url is missing. |
| include           | array   | No       | Associated facets to return with the merge request. Any of diffs, commits, notes, pipelines, discussions, approvals, or conflicts. You can request several facets in one call. |
| detail            | string  | No       | Level of diff detail. One of none for summary counts only, stats for per-file additions and deletions, or full_patch for per-file patch text plus the per-file stats. Default is stats. Applies only when include contains diffs. Cannot be full_patch when include has other facets. |
| diffs_after       | string  | No       | Cursor for forward pagination of files. Applies only when include contains diffs and detail is full_patch. |
| diffs_first       | integer | No       | Number of files to return after the cursor, up to 100. Applies only when include contains diffs and detail is full_patch. |
| notes_after       | string  | No       | Cursor for forward pagination of notes. Applies only when include contains notes. |
| notes_first       | integer | No       | Number of notes to return after the cursor, up to 100. Applies only when include contains notes. |
| notes_before      | string  | No       | Cursor for backward pagination of notes. Applies only when include contains notes. |
| notes_last        | integer | No       | Number of notes to return before the cursor, up to 100. Applies only when include contains notes. |
| commits_after     | string  | No       | Cursor for forward pagination of commits. Applies only when include contains commits. |
