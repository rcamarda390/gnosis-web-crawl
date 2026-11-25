---
title: "GitLab MCP server tools: get_merge_request (cont. 2)"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab MCP server tools: get_merge_request (cont. 2)."
relates_to:
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools.md
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools-6.md
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools-8.md
---

# GitLab MCP server tools

> Source: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab MCP server tools: get_merge_request (cont. 2).

## get_merge_request (cont. 2)

| Parameter           | Type    | Required | Description |
|---------------------|---------|----------|-------------|
| commits_first     | integer | No       | Number of commits to return after the cursor, up to 100. Applies only when include contains commits. |
| pipelines_after   | string  | No       | Cursor for forward pagination of pipelines. Applies only when include contains pipelines. |
| pipelines_first   | integer | No       | Number of pipelines to return after the cursor, up to 100. Applies only when include contains pipelines. |

The diffs facet returns change statistics by default: overall totals and per-file additions and
deletions. To get patch text, set detail to full_patch.

The commits and pipelines facets return up to 100 entries per call. Each response carries
pageInfo.hasNextPage and pageInfo.endCursor. Pass that cursor back as commits_after or
pipelines_after to read the next page.

The notes facet also pages backward with notes_last and notes_before. To read the newest
notes, pass notes_last without notes_first or notes_after. If you pass notes_first, the
call pages forward and ignores notes_last and notes_before. If you pass notes_last without
notes_first, the call pages backward and ignores notes_after. If you pass only cursors,
notes_after takes precedence over notes_before.
Each note returns its position (the file and line of a diff comment) and
its discussion (the thread it belongs to, and whether the thread is resolved). The response also
includes resolvedDiscussionsCount and resolvableDiscussionsCount.

In the notes and discussions facets, each note also lists up to 20 of its suggestions.
Each suggestion has a numeric id, toContent (the suggested text), and applied (whether the
suggestion is applied). Pass the id to
apply_suggestion to apply that suggestion.

## get_merge_request (cont. 3)

The conflicts facet returns raw conflict file content, including Git conflict markers. It is
available only when the merge request cannot be merged and you can push to the source branch, and
is null until mergeability has been checked. Read the base conflicts field to determine the state.

Example:

```plaintext
Get merge request 15 in project gitlab-org/gitlab with its commits
```

## list_duo_agents_and_flows

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/work_items/617173) in GitLab 19.5.
- include_triggers parameter [added](https://gitlab.com/gitlab-org/gitlab/-/work_items/640203) in GitLab 19.7.
- url parameter [added](https://gitlab.com/gitlab-org/gitlab/-/work_items/640950) in GitLab 19.7.
- [Changed](https://gitlab.com/gitlab-org/gitlab/-/work_items/631699) can_start_session to check access to GitLab Duo Agentic Chat for foundational agents that don't need the repository in GitLab 19.7.

This tool is part of the [duo_agent_platform](by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server.md) toolset.

Lists the GitLab Duo agents and flows enabled in a project, so you can discover what is
available instead of guessing a flow name. Which agents and flows a project offers is
configured per project, and their IDs differ between projects.

Each entry includes can_start_session, which is true for a flow you have permission to run,
and for a foundational chat agent when you can run sessions in CI in the project. A foundational
chat agent that doesn't need the repository, such as Data Analyst, runs without a CI job, so it is
true when you can use GitLab Duo Agentic Chat in the project. The default
GitLab Duo agent, other agents, and external agents are listed for discovery only, and
can_start_session is always false for them. It is also false for a flow you cannot execute,
or whose version is unreleased or still a draft.

If you do not have a GitLab Ultimate subscription, a foundational chat agent that requires it is
either not listed or listed with can_start_session set to false.

Only flows with can_start_session set to true include the ai_catalog_item_consumer_id that
start_duo_session takes. To start a foundational chat agent, pass its workflow_definition as
agent. Descriptions might be truncated.
