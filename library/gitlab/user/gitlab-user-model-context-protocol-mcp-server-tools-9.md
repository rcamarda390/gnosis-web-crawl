---
title: "GitLab MCP server tools: start_duo_session"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab MCP server tools: start_duo_session."
relates_to:
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools.md
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools-8.md
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools-10.md
---

# GitLab MCP server tools

> Source: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab MCP server tools: start_duo_session.

## start_duo_session

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/work_items/607619) in GitLab 19.5.
- [Changed](https://gitlab.com/gitlab-org/gitlab/-/work_items/631699) to run foundational agents that don't need the repository without a CI job in GitLab 19.7.

This tool is part of the [duo_agent_platform](by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server.md) toolset.

Starts an asynchronous GitLab Duo Agent Platform session to accomplish a goal in a project.
Returns a workflow_id immediately. Use get_duo_session with that ID to track progress and retrieve the final result.

These tools are listed only when GitLab Duo Agent Platform is available for you.
For more information, see [select tool groups](by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server.md).

A flow runs in a CI job that can push commits and open merge requests, and so does a
foundational agent that needs the repository. A foundational agent that doesn't need it, such as
Data Analyst, runs without a CI job and answers in seconds.

Provide exactly one of url or project_id. Provide at most one of flow, flow_item_id,
ai_catalog_item_consumer_id, or agent.

## start_duo_session (cont. 1)

| Parameter                     | Type    | Required | Description |
|-------------------------------|---------|----------|-------------|
| url                         | string  | No       | Full GitLab URL of the project (for example, https://gitlab.com/group/project). Do not use with project_id. |
| project_id                  | string  | No       | Numeric ID or full path of the project (for example, gitlab-org/gitlab). Do not use with url. |
| goal                        | string  | Yes      | Natural-language goal for the session (for example, Fix the flaky spec in issue #1234 and open a merge request). Some flows take a URL instead, for example the failed pipeline's URL for fix_pipeline/v1. |
| flow                        | string  | No       | Foundational flow reference (for example, developer/v1, fix_pipeline/v1). Defaults to developer/v1 when no flow or agent is supplied. Do not use with flow_item_id, ai_catalog_item_consumer_id, or agent. |
| flow_item_id                | integer | No       | AI Catalog item ID of a custom flow enabled in the project. The latest released version is run. Do not use with flow, ai_catalog_item_consumer_id, or agent. |
| ai_catalog_item_consumer_id | integer | No       | ID of the AI Catalog item consumer that configures which flow to run. Use list_duo_agents_and_flows to find it. Do not use with flow, flow_item_id, or agent. |
| agent                       | string  | No       | Reference of a foundational agent to run (for example, analytics_agent/v1). The default GitLab Duo agent cannot be started. Do not use with flow, flow_item_id, or ai_catalog_item_consumer_id. |

The flow must be enabled for the project, or for an ancestor group of the project. If the flow is
not enabled, the tool returns an error.

A flow behind a feature flag runs only when that flag is enabled. If a flow doesn't meet these
conditions, the tool returns an error.
