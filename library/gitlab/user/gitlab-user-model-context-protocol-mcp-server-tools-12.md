---
title: "GitLab MCP server tools: send_duo_session_input"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab MCP server tools: send_duo_session_input."
relates_to:
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools.md
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools-11.md
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools-13.md
---

# GitLab MCP server tools

> Source: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab MCP server tools: send_duo_session_input.

## send_duo_session_input

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/work_items/617171) in GitLab 19.5.
- [Changed](https://gitlab.com/gitlab-org/gitlab/-/work_items/631699) to continue sessions of foundational agents that don't need the repository without a CI job in GitLab 19.7.

This tool is part of the [duo_agent_platform](by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server.md) toolset.

Answers a GitLab Duo Agent Platform session that is waiting for input: approves or rejects a
pending plan or tool call, or replies to a question the agent asked. Works for sessions started
from ai_catalog_item_consumer_id and for those started from agent. A session accepts input
when it is waiting with status input_required, plan_approval_required, or
tool_call_approval_required. A session that runs in CI accepts it once its last CI job has finished.

A session that ran in a CI job continues in a new one. A session that ran without a CI job
continues without one, and accepts one answer at a time: input sent while the agent is still
working is refused until the session pauses again. The response includes a suggested polling
delay; use get_duo_session with the same workflow_id to follow progress.

## send_duo_session_input (cont. 1)

| Parameter        | Type    | Required | Description |
|------------------|---------|----------|-------------|
| workflow_id    | integer | Yes      | ID of the Duo session, as returned by list_duo_sessions or get_duo_session. |
| human_approval | boolean | Yes      | true approves the pending plan or tool call. Do not include human_message with true, or the tool rejects the call instead of resuming the session. false rejects it: include human_message so the agent continues with your feedback. Without one, the agent is told not to proceed and the session continues. |
| human_message  | string  | No       | Your feedback for the agent, or your answer when the session asked a question, up to 2000 characters. Provide it with human_approval=false. With human_approval=true, the tool rejects the call instead of resuming the session. |

Examples:

```plaintext
Approve the plan for Duo session 42
```

```plaintext
Reject the plan for Duo session 42 and ask it to also add tests
```

## list_merge_requests

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/246413) in GitLab 19.3.
- group_id parameter and group scope [added](https://gitlab.com/gitlab-org/gitlab/-/work_items/606934) in GitLab 19.4.
- [Changed](https://gitlab.com/gitlab-org/gitlab/-/work_items/639870) to return reviewers, labels, draft status, and timestamps, and to accept reviewer_wildcard_id, in GitLab 19.7.

This tool is part of the [merge_requests](by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server.md) toolset.

Lists or searches merge requests in a GitLab project or group, returning compact merge request metadata,
including reviewers, labels, draft status, and creation and update timestamps.
Group scope always includes merge requests from every project in the group and its subgroups, but excludes
merge requests from archived projects.
A group result also includes the owning project path of each merge request, for use with get_merge_request.
