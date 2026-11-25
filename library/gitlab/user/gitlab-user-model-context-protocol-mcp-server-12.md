---
title: "GitLab MCP server: Supported MCP protocol versions"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/model_context_protocol/mcp_server
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab MCP server: Supported MCP protocol versions."
relates_to:
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server.md
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-11.md
---

# GitLab MCP server

> Source: https://docs.gitlab.com/user/model_context_protocol/mcp_server · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab MCP server: Supported MCP protocol versions.

## Supported MCP protocol versions

The GitLab MCP server negotiates the protocol version in the initialize request.
If the client requests a version that the server does not support, the server returns
a JSON-RPC error that lists the supported versions.

| Protocol version | Support |
|------------------|---------|
| 2025-11-25     | Supported. The server also answers with this version when a client asks for a newer version. |
| 2025-06-18     | Supported. |
| 2025-03-26     | Supported. |
| 2026-07-28     | Accepted in the initialize request only. The server answers with 2025-11-25, because it does not implement the stateless features of this version yet. For progress, see [issue 627825](https://gitlab.com/gitlab-org/gitlab/-/work_items/627825). |

GitLab continues to support a protocol version after the MCP specification deprecates it.
The removal of a protocol version is a breaking change.
GitLab announces the removal in the [deprecations and removals](https://docs.gitlab.com/update/deprecations.md) page
before the version is removed.

## Audit events

GitLab can record an AI audit event for each tool call that a client makes to the GitLab MCP server.
For more information, see
[audit events for the GitLab MCP server](https://docs.gitlab.com/user/ai-governance/ai-audit-events.md#audit-events-for-the-gitlab-mcp-server).

## Related topics

- [MCP servers in the AI Catalog](https://docs.gitlab.com/user/gitlab_duo/model_context_protocol/ai_catalog_mcp_servers.md)
