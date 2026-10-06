---
title: "GitLab MCP server tools: `get_merge_request` (cont. 2)"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use GitLab MCP server tools: `get_merge_request` (cont. 2)."
relates_to: ["gitlab-user-model-context-protocol-mcp-server-tools", "gitlab-user-model-context-protocol-mcp-server-tools-4", "gitlab-user-model-context-protocol-mcp-server-tools-6"]
---

# GitLab MCP server tools

> Source: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use GitLab MCP server tools: `get_merge_request` (cont. 2).

## `get_merge_request` (cont. 2)

| Parameter           | Type    | Required | Description |
|---------------------|---------|----------|-------------|
| `commits_after`     | string  | No       | Cursor for forward pagination of commits. Applies only when `include` is `["commits"]`. |
| `commits_first`     | integer | No       | Number of commits to return after the cursor, up to 100. Applies only when `include` is `["commits"]`. |
| `pipelines_after`   | string  | No       | Cursor for forward pagination of pipelines. Applies only when `include` is `["pipelines"]`. |
| `pipelines_first`   | integer | No       | Number of pipelines to return after the cursor, up to 100. Applies only when `include` is `["pipelines"]`. |

The `diffs` facet returns change statistics by default: overall totals and per-file additions and
deletions. To get patch text, set `detail` to `full_patch`.

The `commits` and `pipelines` facets return up to 100 entries per call. Each response carries
`pageInfo.hasNextPage` and `pageInfo.endCursor`. Pass that cursor back as `commits_after` or
`pipelines_after` to read the next page.

The `notes` facet also pages backward with `notes_last` and `notes_before`. To read the newest
notes, pass `notes_last` without `notes_first` or `notes_after`. Mixing both directions in one
call returns an error. Each note returns its `position` (the file and line of a diff comment) and
its `discussion` (the thread it belongs to, and whether the thread is resolved). The response also
includes `resolvedDiscussionsCount` and `resolvableDiscussionsCount`.

The `conflicts` facet returns raw conflict file content, including Git conflict markers. It is
available only when the merge request cannot be merged and you can push to the source branch, and
is `null` until mergeability has been checked. Read the base `conflicts` field to determine the state.

Example:

```plaintext
Get merge request 15 in project gitlab-org/gitlab with its commits
```

## `list_duo_agents_and_flows`

{{< history >}}

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/work_items/617173) in GitLab 19.5.

{{< /history >}}

Lists the GitLab Duo agents and flows enabled in a project, so you can discover what is
available instead of guessing a flow name. Which agents and flows a project offers is
configured per project, and their IDs differ between projects.

Each entry includes `can_start_session`, which is `true` for a flow you have permission to run,
and for a foundational chat agent the instance has a flow configuration for when you can run
sessions in CI in the project. GitLab Duo itself, other agents, and external agents are listed for
discovery and are never startable, and a flow you cannot execute, or whose version is unreleased or
still a draft, is listed as not startable too. Only startable flows carry the
`ai_catalog_item_consumer_id` that `start_duo_session` takes; a foundational chat agent is started
by passing its `workflow_definition` as `agent`. Descriptions might be truncated.

The list covers the agents, flows and external agents configured in the project, plus the
foundational chat agents. The chat agents are a fixed list rather than part of the paginated
project results, so they are returned with the first page only, and are omitted unless agents
are included. They come in addition to `first`, so the first page can contain more
entries than you asked for. They carry a `workflow_definition` instead of an
`ai_catalog_item_consumer_id`, which also tells apart the two agents that share the display
name `GitLab Duo`; entries configured in the project have `workflow_definition` set to `null`.

Foundational chat agents are governed by the project's top-level group on GitLab.com, and by the
organization on GitLab Self-Managed, rather than by the project.
