---
title: "Troubleshooting the GitLab MCP server"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/model_context_protocol/mcp_server_troubleshooting
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Troubleshooting the GitLab MCP server."
relates_to:
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-troubleshooting-2.md
---

# Troubleshooting the GitLab MCP server

> Source: https://docs.gitlab.com/user/model_context_protocol/mcp_server_troubleshooting · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Troubleshooting the GitLab MCP server.

- Tier: Free, Premium, Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated
- Status: Generally available

When working with the GitLab MCP server, you might encounter the following issues.

## Error: 403 Forbidden

You might get this error when you start the GitLab MCP server. You might also get this error
when POST /api/v4/mcp or GET /api/v4/mcp returns 403 Forbidden after the OAuth flow
completes.

In GitLab 19.4 and earlier, the same issue returns 404 Not Found instead. Both status codes
share the same causes.

To resolve this issue, make sure you meet the
[prerequisites for the GitLab MCP server](by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server.md).

To find the cause, read the message in the response body. Administrators can also check the
denial_reason field in the [mcp.log](https://docs.gitlab.com/administration/logs/_index.md#mcplog) file:

- MCP server disabled for this instance (denial_reason: instance_setting_disabled):
  On GitLab Self-Managed, an administrator
  [turned off](https://docs.gitlab.com/administration/settings/visibility_and_access_controls.md#allow-access-to-the-mcp-server)
  the MCP server for the instance.
- MCP server not enabled for any of your groups (denial_reason: no_enabled_namespace):
  On GitLab.com, no top-level group you belong to has the MCP server
  [turned on](https://docs.gitlab.com/user/group/access_and_permissions.md#allow-access-to-the-mcp-server).
  For a newly created group, see
  [Error: MCP server not enabled for any of your groups](https://docs.gitlab.com/user/group/access_and_permissions.md#error-mcp-server-not-enabled-for-any-of-your-groups).

> [!note]
> 404 errors returned by a REST-backed tool call, for example 404 Project Not Found,
> appear in the JSON-RPC response body with isError: true, and in mcp.log with
> tool_status set to not_found. Other tool call failures also appear in the response
> body with isError: true, and in mcp.log with a tool_status that describes what
> happened.

## Error: Server's protocol version is not supported: 2025-06-18

In GitLab 18.6 and earlier, you might get this error when the MCP client library
does not support the GitLab MCP server protocol specification.

To resolve this issue, ask the AI tool provider
to update their client implementation.

## Error: 429 Too Many Requests

Your MCP client might stop working and report a generic HTTP or connection error, and every request
fails until the rate limit period resets. This happens when a rate limit is exceeded: either the
MCP server rate limit or the authenticated API rate limit, because MCP server requests count against
both. GitLab refuses the request before it reaches the MCP server, so no tool runs. Unlike a
rate_limited tool result, this is not a 200 OK that carries
an error result.

The response is HTTP 429 with content type text/plain and, by default, the body Retry later.
It is not a JSON-RPC message, so an MCP client cannot read it as an MCP response.

To confirm the cause, check the response headers:

- RateLimit-Name identifies which limit was reached. On GitLab Self-Managed, the MCP server limit
  is throttle_authenticated_mcp. Any other value means a different limit, such as the general
  authenticated API limit.
- Retry-After is the number of seconds to wait before you retry. It is the time remaining in the
  current period, not the full period. Clients should honor it rather than retry immediately.

The response also includes the other
[rate limit headers](https://docs.gitlab.com/administration/settings/user_and_ip_rate_limits.md#response-headers).

Before the limit is reached, successful 200 OK responses already include RateLimit-Remaining,
so a client or proxy that reads headers can see the limit approaching.

Administrators can also check the logs:
