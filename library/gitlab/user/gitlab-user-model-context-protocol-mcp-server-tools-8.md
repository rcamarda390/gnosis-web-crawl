---
title: "GitLab MCP server tools: list_duo_agents_and_flows (cont. 1)"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab MCP server tools: list_duo_agents_and_flows (cont. 1)."
relates_to:
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools.md
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools-7.md
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools-9.md
---

# GitLab MCP server tools

> Source: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab MCP server tools: list_duo_agents_and_flows (cont. 1).

## list_duo_agents_and_flows (cont. 1)

The list covers the agents, flows and external agents configured in the project, plus the
foundational chat agents. The chat agents are a fixed list rather than part of the paginated
project results, so they are returned with the first page only, and are omitted unless agents
are included. They come in addition to first, so the first page can contain more
entries than you asked for. They carry a workflow_definition instead of an
ai_catalog_item_consumer_id, which also tells apart the two agents that share the display
name GitLab Duo; entries configured in the project have workflow_definition set to null.

Foundational chat agents are governed by the project's top-level group on GitLab.com, and by the
organization on GitLab Self-Managed, rather than by the project.

| Parameter          | Type    | Required | Description |
|--------------------|---------|----------|-------------|
| url              | string  | No       | URL of the project. Provide exactly one of url or project_id. |
| project_id       | string  | No       | Numeric ID or full path of the project. Provide exactly one of url or project_id. |
| item_type        | string  | No       | Return only agent, flow or third_party_flow entries. All kinds are returned when omitted. |
| include_triggers | boolean | No       | Return the triggers of each entry, and keep disabled entries in the list. Default is false. |
| after            | string  | No       | Cursor for forward pagination. |
| first            | integer | No       | Number of agents and flows to return for forward pagination. Default is 20, maximum is 100. |

Each call returns a single page of results.
If more pages exist, the response includes pageInfo.endCursor that you can pass as after.

Items that are configured but disabled are dropped after the page is fetched, so a page can
hold fewer entries than first, or none at all, while pageInfo.hasNextPage is still true.
Keep paging until hasNextPage is false instead of stopping at an empty page.

## list_duo_agents_and_flows (cont. 2)

When include_triggers is true, disabled entries are kept, because a disabled flow does not
run when its triggers fire. Each entry then also includes:

- enabled: whether the entry is enabled in the project.
- triggers: the [triggers](https://docs.gitlab.com/user/duo_agent_platform/triggers/_index.md) that start the entry, each with:
  - id: numeric ID of the trigger.
  - description: description of the trigger.
  - event_types: the events that start the trigger, such as mention, assign, or scheduled.
  - kind: event or scheduled. Security policy triggers have no kind.
  - active: whether the trigger is active.
  - last_run: the status, started_at, finished_at, and error of the most recent run,
    or null if the trigger has never run. For an entry inherited from the top-level group,
    last_run does not include sessions that its triggers started, so null does not mean
    the trigger never ran.

triggers is null if you or your token do not have permission to view the entry's triggers.
For an entry inherited from the top-level group, those are the group's triggers.
Foundational chat agents have no triggers.

Examples:

```plaintext
Which Duo flows can I run in gitlab-org/gitlab?
```

```plaintext
Why didn't the review flow run on my merge request in gitlab-org/gitlab?
```
