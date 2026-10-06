---
title: "GitLab MCP server: HTTP transport (recommended)"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/model_context_protocol/mcp_server
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use GitLab MCP server: HTTP transport (recommended)."
relates_to: ["gitlab-user-model-context-protocol-mcp-server", "gitlab-user-model-context-protocol-mcp-server-3"]
---

# GitLab MCP server

> Source: https://docs.gitlab.com/user/model_context_protocol/mcp_server · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use GitLab MCP server: HTTP transport (recommended).

## HTTP transport (recommended)

{{< history >}}

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/577575) in GitLab 18.6.
- Tool prefixing [added](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/230406) in GitLab 18.11.

{{< /history >}}

To configure the GitLab MCP server by using HTTP transport, use this format:

- Replace `<gitlab.example.com>` with:
  - On GitLab Self-Managed, your GitLab instance URL.
  - On GitLab.com, `gitlab.com`.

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
`X-Gitlab-Mcp-Server-Tool-Name-Prefix` HTTP header.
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

## Select tool groups (toolsets)

To limit the tools returned by the GitLab MCP server to specific groups, configure the
`X-Gitlab-Enabled-Mcp-Server-Toolsets` HTTP header with a comma-separated list of toolset names.

Available toolsets:

| Toolset | Included by default |
|---------|----------------------|
| `meta` | Always |
| `core` | Yes |
| `merge_requests` | Yes |
| `work_items` | Yes |
| `repository` | Yes |
| `ci` | Yes |
| `duo_agent_platform` | Yes |
| `wikis` | No (opt-in) |
| `code_security` | No (opt-in) |

To include an opt-in toolset, add it to the header value explicitly. To request every toolset,
including all opt-in toolsets, set the header to `all`.

When you omit both headers, the server returns the default toolsets. If you omit the toolsets header
but set `X-Gitlab-Enabled-Mcp-Server-Tools`, the server returns only the tools you named, without any
default toolsets or `meta` tools.

Toolset names in the `X-Gitlab-Enabled-Mcp-Server-Toolsets` header are matched without regard to
case, so `ci`, `CI`, and `Ci` are all accepted.

An unrecognized toolset name in the header returns a `400` error.

If you also set `X-Gitlab-Enabled-Mcp-Server-Tools`, the server returns the union of both lists,
not the intersection. Setting both headers never returns fewer tools than either header alone.

```json
{
  "mcpServers": {
    "GitLab": {
      "type": "http",
      "url": "https://<gitlab.example.com>/api/v4/mcp",
      "headers": {
        "X-Gitlab-Enabled-Mcp-Server-Toolsets": "core,work_items"
      }
    }
  }
}
```

The way you set this header depends on how your client is configured. Check your client's
section on this page for its configuration format.
