---
title: "GitLab MCP server tools: `get_duo_session`"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use GitLab MCP server tools: `get_duo_session`."
relates_to: ["gitlab-user-model-context-protocol-mcp-server-tools", "gitlab-user-model-context-protocol-mcp-server-tools-7", "gitlab-user-model-context-protocol-mcp-server-tools-9"]
---

# GitLab MCP server tools

> Source: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use GitLab MCP server tools: `get_duo_session`.

## `get_duo_session`

{{< history >}}

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/work_items/607634) in GitLab 19.4. `get_duo_workflow_status` is also accepted as an alias.
- [Changed](https://gitlab.com/gitlab-org/gitlab/-/work_items/627561) to return the merge requests, work items and comments the session created, to vary the polling delay by status, and to report `status` with underscores (`input_required` rather than `input required`) to match `list_duo_sessions`, in GitLab 19.5.
- [Changed](https://gitlab.com/gitlab-org/gitlab/-/work_items/631690) to return why a failed session failed and a link to its CI job, in GitLab 19.5.

{{< /history >}}

Checks the status of a GitLab Duo Agent Platform session. Running sessions include a suggested
polling delay, which is longer while the session waits for its CI job to start. Finished sessions
and completed chat turns include the latest agent answer. Any merge request, work item or comment
the session created is included once it exists, as `created_merge_requests`, `created_work_items`
and `created_notes`. Each is an array, empty when the session created nothing of that kind.
Sessions waiting for approval include instructions for continuing the session with
`send_duo_session_input`.

Failed sessions also include:

- `failure_reason`: the reason recorded for the failure, or `null` if no reason was recorded.
- `job_url`: the CI job that ran the session, or `null` if no CI job ran or you cannot read its log.

When a session failed before its agent started, the response says it made no changes and can be
started again. Sessions older than 30 days do not include this message. Checkpoints older than 30
days are not retained, so the tool cannot identify if the agent ran the session.

| Parameter     | Type    | Required | Description |
|---------------|---------|----------|-------------|
| `workflow_id` | integer | Yes      | ID of the Duo session, as returned by `start_duo_session` or `list_duo_sessions`. |

Example:

## `get_duo_session` (cont. 1)

```plaintext
Check the status of Duo session 42
```

## `send_duo_session_input`

{{< history >}}

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/work_items/617171) in GitLab 19.5.

{{< /history >}}

Answers a GitLab Duo Agent Platform session that is waiting for input: approves or rejects a
pending plan or tool call, or replies to a question the agent asked. Works for sessions started
from `ai_catalog_item_consumer_id` and for those started from `agent`. A session accepts input
once its last CI job has finished, whether it is waiting with status `input_required`,
`plan_approval_required`, or `tool_call_approval_required`.

The session continues in a CI job. The response includes a suggested polling delay; use
`get_duo_session` with the same `workflow_id` to follow progress.

| Parameter        | Type    | Required | Description |
|------------------|---------|----------|-------------|
| `workflow_id`    | integer | Yes      | ID of the Duo session, as returned by `list_duo_sessions` or `get_duo_session`. |
| `human_approval` | boolean | Yes      | `true` approves the pending plan or tool call. Do not include `human_message` with `true`, or the tool rejects the call instead of resuming the session. `false` rejects it: include `human_message` so the agent continues with your feedback. Without one, the agent is told not to proceed and the session continues. |
| `human_message`  | string  | No       | Your feedback for the agent, or your answer when the session asked a question, up to 2000 characters. Provide it with `human_approval=false`. With `human_approval=true`, the tool rejects the call instead of resuming the session. |

Examples:

```plaintext
Approve the plan for Duo session 42
```

```plaintext
Reject the plan for Duo session 42 and ask it to also add tests
```
