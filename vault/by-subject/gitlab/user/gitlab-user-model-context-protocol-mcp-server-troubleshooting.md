---
title: "Troubleshooting the GitLab MCP server"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/model_context_protocol/mcp_server_troubleshooting
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Troubleshooting the GitLab MCP server."
relates_to: ["gitlab-user-model-context-protocol-mcp-server-troubleshooting-2"]
---

# Troubleshooting the GitLab MCP server

> Source: https://docs.gitlab.com/user/model_context_protocol/mcp_server_troubleshooting · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Troubleshooting the GitLab MCP server.

{{< details >}}

- Tier: Free, Premium, Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated
- Status: Beta

{{< /details >}}

When working with the GitLab MCP server, you might encounter the following issues.

## Error: `403 Forbidden`

You might get this error when you start the GitLab MCP server. You might also get this error
when `POST /api/v4/mcp` or `GET /api/v4/mcp` returns `403 Forbidden` after the OAuth flow
completes.

In GitLab 19.4 and earlier, the same issue returns `404 Not Found` instead. Both status codes
share the same causes.

To resolve this issue, make sure you meet the
[prerequisites for the GitLab MCP server](mcp_server.md#prerequisites).

To find the cause, read the message in the response body. Administrators can also check the
`denial_reason` field in the [`mcp.log`](../../administration/logs/_index.md#mcplog) file:

- `MCP server disabled for this instance` (`denial_reason`: `instance_setting_disabled`):
  On GitLab Self-Managed, an administrator
  [turned off](../../administration/settings/visibility_and_access_controls.md#allow-access-to-the-mcp-server)
  the MCP server for the instance.
- `MCP server not enabled for any of your groups` (`denial_reason`: `no_enabled_namespace`):
  On GitLab.com, no top-level group you belong to has the MCP server
  [turned on](../group/access_and_permissions.md#allow-access-to-the-mcp-server).

> [!note]
> `404` errors returned by a REST-backed tool call, for example `404 Project Not Found`,
> appear in the JSON-RPC response body with `isError: true`, and in `mcp.log` with
> `tool_status` set to `not_found`. Other tool call failures also appear in the response
> body with `isError: true`, and in `mcp.log` with a `tool_status` that describes what
> happened.

## Error: `Server's protocol version is not supported: 2025-06-18`

In GitLab 18.6 and earlier, you might get this error when the MCP client library
does not support the GitLab MCP server protocol specification.

To resolve this issue, ask the AI tool provider
to update their client implementation.

## Error: `rate_limited` tool result

You might get a tool result with `isError: true`, even though the MCP server itself returned `200 OK`.
This happens when a tool call hits a rate limit on the underlying GitLab API endpoint it calls, for
example the search rate limit when a search tool runs.

The MCP server does not return `429 Too Many Requests` for this case. Instead, it follows the Model
Context Protocol specification, which classifies API failures as tool execution errors reported in
the result so a client or language model can read them and self-correct.

The `content` field contains a human-readable message, for example:

```plaintext
Rate limited by search_rate_limit. Retry after 60 seconds.
```

The `structuredContent` field contains machine-readable retry detail:

```json
{
  "error": {
    "type": "rate_limited",
    "retry_after_seconds": 60,
    "limit": "search_rate_limit",
    "message": "This endpoint has been requested too many times. Try again later."
  }
}
```

To resolve this issue, wait and retry the tool call. When you build an MCP client, check
`error.type == "rate_limited"` rather than match on the message text, because the wording can change.
Use `limit` to identify which rate limit was hit, as a single tool call can consume more than one.
Treat `retry_after_seconds` as a safe upper bound rather than an exact wait time, because it is the
full rate limit period rather than the time remaining in the current window.

> [!note]
> `retry_after_seconds` and `limit` are present only when the endpoint that GitLab called provided
> them. Always handle a response where these fields are absent. Administrators can change rate limits
> for individual endpoints, so actual values vary by instance.
