---
title: "Model Context Protocol"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/gitlab_duo/model_context_protocol
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-12"
task: "Use Model Context Protocol."
relates_to:
---

# Model Context Protocol

> Source: https://docs.gitlab.com/user/gitlab_duo/model_context_protocol · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Model Context Protocol.

- Tier: Premium, Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated
- Status: Generally available

The Model Context Protocol (MCP) is an open standard that connects AI assistants to existing tools and data sources.
MCP works as a universal adapter. Instead of creating separate custom connections for each software platform,
you can use a single standardized protocol for system communication.

For example, an AI assistant can pull customer data from your CRM, check project status in GitLab,
and refer to documentation from your wiki through the same protocol. This approach
reduces configuration for developers and creates more powerful AI assistants with
access to the context they need.

GitLab supports MCP in two ways:

- [MCP clients](https://docs.gitlab.com/user/gitlab_duo/mcp_clients.md): Connect GitLab Duo features like GitLab Duo Agentic Chat
  to external MCP servers for access to data and tools from other systems to
  provide more comprehensive assistance.

- [MCP server](by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server.md): Connect external AI tools to your GitLab instance.
  Connected tools have secure access to your projects, issues, merge requests,
  and other GitLab data.

## Related topics

- [Get started with the MCP](https://modelcontextprotocol.io/docs/getting-started/intro)
