---
title: "GitLab MCP server tools: get_duo_session"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab MCP server tools: get_duo_session."
relates_to:
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools.md
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools-10.md
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools-12.md
---

# GitLab MCP server tools

> Source: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab MCP server tools: get_duo_session.

## get_duo_session

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/work_items/607634) in GitLab 19.4. get_duo_workflow_status is also accepted as an alias.
- [Changed](https://gitlab.com/gitlab-org/gitlab/-/work_items/627561) to return the merge requests, work items and comments the session created, to vary the polling delay by status, and to report status with underscores (input_required rather than input required) to match list_duo_sessions, in GitLab 19.5.
- [Changed](https://gitlab.com/gitlab-org/gitlab/-/work_items/631690) to return why a failed session failed and a link to its CI job, in GitLab 19.5.
- [Changed](https://gitlab.com/gitlab-org/gitlab/-/work_items/640198) to return the merge requests and work items the session was started from in GitLab 19.7.

This tool is part of the [duo_agent_platform](by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server.md) toolset.

Checks the status of a GitLab Duo Agent Platform session. Running sessions include a suggested
polling delay, which is longer while the session waits for its CI job to start, and shorter for a
session that runs without a CI job. Finished sessions
and completed chat turns include the latest agent answer. The merge requests and work items the
session was started from are included as source_merge_requests and source_work_items. Each is an
array, empty when the session has no source of that kind. Entries have id (the GraphQL global ID),
iid, title, and url. If the source could not be read (for example, a timeout), both arrays are
empty and source_artifacts_unreadable is true, so a caller can tell that apart from a session
with no source.

## get_duo_session (cont. 1)

Any merge request, work item or comment
the session created is included once it exists, as created_merge_requests, created_work_items
and created_notes. Each is an array, empty when the session created nothing of that kind, and
holds at most the 20 most recent items. When a list is cut off, artifacts_truncated names the
lists that were cut and artifact_limit gives the cap. Use get_merge_request with
include: ["notes"] to page through every comment on a merge request.
Sessions waiting for approval include instructions for continuing the session with
send_duo_session_input.

Failed sessions also include:

- failure_reason: the reason recorded for the failure, or null if no reason was recorded.
- job_url: the CI job that ran the session, or null if no CI job ran or you cannot read its log.

When a session failed before its agent started, the response says it made no changes and can be
started again. Sessions older than 30 days do not include this message. Checkpoints older than 30
days are not retained, so the tool cannot identify if the agent ran the session.

| Parameter     | Type    | Required | Description |
|---------------|---------|----------|-------------|
| workflow_id | integer | Yes      | ID of the Duo session, as returned by start_duo_session or list_duo_sessions. |

Example:

```plaintext
Check the status of Duo session 42
```
