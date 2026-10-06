---
title: "GitLab MCP server tools: `list_duo_agents_and_flows` (cont. 1)"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use GitLab MCP server tools: `list_duo_agents_and_flows` (cont. 1)."
relates_to: ["gitlab-user-model-context-protocol-mcp-server-tools", "gitlab-user-model-context-protocol-mcp-server-tools-5", "gitlab-user-model-context-protocol-mcp-server-tools-7"]
---

# GitLab MCP server tools

> Source: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use GitLab MCP server tools: `list_duo_agents_and_flows` (cont. 1).

## `list_duo_agents_and_flows` (cont. 1)

| Parameter    | Type    | Required | Description |
|--------------|---------|----------|-------------|
| `project_id` | string  | Yes      | Numeric ID or full path of the project to list agents and flows for. |
| `item_type`  | string  | No       | Return only `agent`, `flow` or `third_party_flow` entries. All kinds are returned when omitted. |
| `after`      | string  | No       | Cursor for forward pagination. |
| `first`      | integer | No       | Number of agents and flows to return for forward pagination. Default is 20, maximum is 100. |

Each call returns a single page of results.
If more pages exist, the response includes `pageInfo.endCursor` that you can pass as `after`.

Items that are configured but disabled are dropped after the page is fetched, so a page can
hold fewer entries than `first`, or none at all, while `pageInfo.hasNextPage` is still `true`.
Keep paging until `hasNextPage` is `false` instead of stopping at an empty page.

Example:

```plaintext
Which Duo flows can I run in gitlab-org/gitlab?
```

## `start_duo_session`

{{< history >}}

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/work_items/607619) in GitLab 19.5.

{{< /history >}}

Starts an asynchronous GitLab Duo Agent Platform session to accomplish a goal in a project.
Returns a `workflow_id` immediately. Use `get_duo_session` with that ID to track progress and retrieve the final result.

The session runs in a CI job that can push commits and open merge requests.

Provide exactly one of `url` or `project_id`. Provide at most one of `flow`, `flow_item_id`,
`ai_catalog_item_consumer_id`, or `agent`.

## `start_duo_session` (cont. 1)

| Parameter                     | Type    | Required | Description |
|-------------------------------|---------|----------|-------------|
| `url`                         | string  | No       | Full GitLab URL of the project (for example, `https://gitlab.com/group/project`). Do not use with `project_id`. |
| `project_id`                  | string  | No       | Numeric ID or full path of the project (for example, `gitlab-org/gitlab`). Do not use with `url`. |
| `goal`                        | string  | Yes      | Natural-language goal for the session (for example, `Fix the flaky spec in issue #1234 and open a merge request`). Some flows take a URL instead, for example the failed pipeline's URL for `fix_pipeline/v1`. |
| `flow`                        | string  | No       | Foundational flow reference (for example, `developer/v1`, `fix_pipeline/v1`). Defaults to `developer/v1` when no flow or agent is supplied. Do not use with `flow_item_id`, `ai_catalog_item_consumer_id`, or `agent`. |
| `flow_item_id`                | integer | No       | AI Catalog item ID of a custom flow enabled in the project. The latest released version is run. Do not use with `flow`, `ai_catalog_item_consumer_id`, or `agent`. |
| `ai_catalog_item_consumer_id` | integer | No       | ID of the AI Catalog item consumer that configures which flow to run. Use `list_duo_agents_and_flows` to find it. Do not use with `flow`, `flow_item_id`, or `agent`. |
| `agent`                       | string  | No       | Reference of a foundational agent to run (for example, `analytics_agent/v1`). GitLab Duo itself cannot be started. Do not use with `flow`, `flow_item_id`, or `ai_catalog_item_consumer_id`. |

The flow must be enabled for the project, or for an ancestor group of the project. If the flow is
not enabled, the tool returns an error.
