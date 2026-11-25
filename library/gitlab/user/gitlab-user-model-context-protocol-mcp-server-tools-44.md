---
title: "GitLab MCP server tools: Orbit tools"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab MCP server tools: Orbit tools."
relates_to:
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools.md
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-tools-43.md
---

# GitLab MCP server tools

> Source: https://docs.gitlab.com/user/model_context_protocol/mcp_server_tools · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab MCP server tools: Orbit tools.

## Orbit tools

- Tier: Premium, Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/261207) in GitLab 19.6.

The orbit toolset has one tool for each GitLab Orbit command, for example query_graph.
The Orbit server sets the tool names, descriptions, and input schemas.
Your MCP client gets the current list of tools from the GitLab MCP server.
For the commands and what they do, see [GitLab Orbit endpoint tools](https://docs.gitlab.com/orbit/agents/mcp/#endpoint-tools).

These tools are listed only when you request the orbit toolset and meet the [Orbit requirements](https://docs.gitlab.com/orbit/).
For more information, see [select tool groups](by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server.md).

Example:

```plaintext
Use GitLab Orbit to list the 5 most recently updated projects in my group.
```
