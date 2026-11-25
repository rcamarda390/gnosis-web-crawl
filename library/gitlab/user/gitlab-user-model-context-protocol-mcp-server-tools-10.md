---
title: "GitLab MCP server tools: start_duo_session (cont. 2)"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab MCP server tools: start_duo_session (cont. 2)."
relates_to:
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools.md
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools-9.md
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools-11.md
---

# GitLab MCP server tools

> Source: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab MCP server tools: start_duo_session (cont. 2).

## start_duo_session (cont. 2)

Some flows expect the goal in a specific format, and the tool checks it before it starts the session:

- fix_pipeline/v1 expects the URL of the failed pipeline, in the same project. The session runs
  on the pipeline's branch. If the pipeline belongs to an open merge request, the flow posts its
  suggested fix on that merge request. Otherwise, it opens a new merge request with the fix. If the
  goal is not a pipeline in the project, the tool returns an error and does not start a session.
- code_review/v1 expects the URL or IID of a merge request. The session runs on the merge
  request's source branch.

These are the same branch and merge request that the flow uses when you start it from the
pipeline or merge request in the GitLab UI.

To start a foundational flow, use flow. If you pass a foundational flow's AI Catalog item ID to
flow_item_id, the tool returns an error that names the flow value to use instead.
If you pass a foundational agent's reference to flow, the tool returns an error that names the
agent value to use instead.

The response includes poll_after_seconds as a hint for how long to wait before calling get_duo_session.

Example:

```plaintext
Fix the flaky spec in issue #1234 and open an MR in gitlab-org/gitlab
```

## list_duo_sessions

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/248587) in GitLab 19.3.
- [Changed](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/256101) to accept the statuses parameter in GitLab 19.5.
- [Changed](https://gitlab.com/gitlab-org/gitlab/-/work_items/640198) to return the merge requests and work items each session was started from in GitLab 19.7.

This tool is part of the [duo_agent_platform](by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server.md) toolset.

Lists your GitLab Duo Agent Platform sessions, excluding Duo Chat sessions.
Each session includes its individual status, goal preview, flow definition, and creation timestamp.
Project and group sessions also include a session URL.
The goal preview might be truncated.

Each session also includes source_merge_requests and source_work_items: the merge request or
work item the session was started from.
Each is an array with at most one entry, empty when the session has no source of that kind
or when you cannot read it.
Entries have id (the GraphQL global ID), iid, title, and url.
For older sessions, and for sessions that had a work item added after they started,
these sources can differ from the panel of the session page.
Use get_duo_session to get the sources shown in that panel.

## list_duo_sessions (cont. 1)

| Parameter      | Type    | Required | Description |
|----------------|---------|----------|-------------|
| url          | string  | No       | GitLab URL of the project to filter sessions by. Do not use with project_id. |
| project_id   | string  | No       | Numeric ID or full path of the project to filter sessions by. Do not use with url. |
| status_group | string  | No       | Session status group. One of active, paused, awaiting_input, completed, failed, or canceled. |
| statuses     | array   | No       | Session statuses. One or more of created, running, paused, finished, failed, stopped, input_required, plan_approval_required, tool_call_approval_required, or idle. Do not use with status_group. |
| after        | string  | No       | Cursor for forward pagination. |
| first        | integer | No       | Number of sessions to return for forward pagination. Default is 20, maximum is 100. |

The status_group filter can return sessions with multiple individual statuses.
Use statuses to filter by one or more exact statuses instead.
Each call returns a single page of results.
If more pages exist, the response includes pageInfo.endCursor that you can pass as after.

Example:

```plaintext
List my active Duo Agent Platform sessions in gitlab-org/gitlab
```
