---
title: "GitLab MCP server: Authentication"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/model_context_protocol/mcp_server
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab MCP server: Authentication."
relates_to:
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server.md
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-3.md
---

# GitLab MCP server

> Source: https://docs.gitlab.com/user/model_context_protocol/mcp_server · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab MCP server: Authentication.

## Authentication

The GitLab MCP server accepts the following tokens:

- An OAuth access token with the mcp scope. MCP clients get this token through the OAuth flow
  when they connect, either with dynamic client registration or with a
  pre-registered OAuth application.
- A [fine-grained personal access token](https://docs.gitlab.com/auth/tokens/fine_grained_access_tokens.md) with the
  [MCP tool resource and the Execute permission](https://docs.gitlab.com/auth/tokens/fine_grained_access_tokens_rest.md#mcp-tool).

These tokens cannot have the mcp scope, so the GitLab MCP server rejects them, even with scopes such as api:

- Legacy personal access tokens
- Project access tokens
- Group access tokens

If you use one of these tokens, the GitLab MCP server returns 403 Forbidden with the insufficient_scope error.
The response names the mcp scope, which you can't add to these tokens.
Support for these authentication methods is proposed in [issue 586184](https://gitlab.com/gitlab-org/gitlab/-/work_items/586184).

## Connect a client to the GitLab MCP server

The GitLab MCP server supports two transport types:

- HTTP transport (recommended): Direct connection without additional dependencies.
- stdio transport with mcp-remote: Connection through a proxy (requires Node.js).

Common AI tools support the JSON configuration format for the mcpServers key
and provide different methods to configure the GitLab MCP server settings.

To limit which tools the server returns, see Select tool groups (toolsets).

## HTTP transport (recommended)

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/577575) in GitLab 18.6.
- Tool prefixing [added](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/230406) in GitLab 18.11.

To configure the GitLab MCP server by using HTTP transport, use this format:

- Replace <gitlab.example.com> with:
  - On GitLab Self-Managed, your GitLab instance URL.
  - On GitLab.com, gitlab.com.

```json
{
  "mcpServers": {
    "GitLab": {
      "type": "http",
      "url": "https://<gitlab.example.com>/api/v4/mcp"
    }
  }
}
```

You can add a prefix to tool names by configuring an
X-Gitlab-Mcp-Server-Tool-Name-Prefix HTTP header.
Prefixing can help you avoid tool name conflicts with other MCP servers
or with multiple GitLab instances in your configuration.

The prefix is truncated to the first 32 characters if it exceeds this limit.

```json
{
  "mcpServers": {
    "GitLab": {
      "type": "http",
      "url": "https://<gitlab.example.com>/api/v4/mcp",
      "headers": {
        "X-Gitlab-Mcp-Server-Tool-Name-Prefix": "gitlab_"
      }
    }
  }
}
```
