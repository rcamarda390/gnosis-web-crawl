---
title: "Troubleshooting the GitLab MCP server: Error: 429 Too Many Requests (cont. 1)"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/model_context_protocol/mcp_server_troubleshooting
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Troubleshooting the GitLab MCP server: Error: 429 Too Many Requests (cont. 1)."
relates_to:
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-troubleshooting.md
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-troubleshooting-3.md
---

# Troubleshooting the GitLab MCP server

> Source: https://docs.gitlab.com/user/model_context_protocol/mcp_server_troubleshooting · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Troubleshooting the GitLab MCP server: Error: 429 Too Many Requests (cont. 1).

## Error: 429 Too Many Requests (cont. 1)

- A refused request appears in the
  [Workhorse log](https://docs.gitlab.com/administration/logs/_index.md#workhorse-logs) with status 429 and uri
  /api/v4/mcp. The entry has no user and no limit name.
- A refused request does not appear in api_json.log or
  [mcp.log](https://docs.gitlab.com/administration/logs/_index.md#mcplog), because it never reaches the API. It also
  does not appear in auth.log, unlike some other GitLab rate limits.
- Requests that were counted but allowed appear in
  [api_json.log](https://docs.gitlab.com/administration/logs/_index.md#api_jsonlog) with a rate_limit_state field
  containing rack_request_mcp:authenticated_mcp:allow. Use this to identify which users consume
  the limit.

To resolve this issue, wait for the number of seconds in Retry-After, then retry.

- On GitLab.com, per-plan limits apply to MCP requests. For the published values, see
  [rate limits](by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server.md).
- On GitLab Self-Managed, the limit is disabled by default. If it is enabled, an administrator can
  [raise or disable it](https://docs.gitlab.com/administration/settings/user_and_ip_rate_limits.md#enable-authenticated-mcp-server-request-rate-limit).

## Error: rate_limited tool result

If you got an HTTP 429 Too Many Requests response instead, see 429 Too Many Requests.

You might get a tool result with isError: true, even though the MCP server itself returned 200 OK.
This happens when a tool call hits a rate limit on the underlying GitLab API endpoint it calls, for
example the search rate limit when a search tool runs.

The MCP server does not return 429 Too Many Requests for this case. Instead, it follows the Model
Context Protocol specification, which classifies API failures as tool execution errors reported in
the result so a client or language model can read them and self-correct.

The content field contains a human-readable message, for example:

```plaintext
Rate limited by search_rate_limit. Retry after 60 seconds.
```

The structuredContent field contains machine-readable retry detail:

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
error.type == "rate_limited" rather than match on the message text, because the wording can change.
Use limit to identify which rate limit was hit, as a single tool call can consume more than one.
Treat retry_after_seconds as a safe upper bound rather than an exact wait time, because it is the
full rate limit period rather than the time remaining in the current window.

> [!note]
> retry_after_seconds and limit are present only when the endpoint that GitLab called provided
> them. Always handle a response where these fields are absent. Administrators can change rate limits
> for individual endpoints, so actual values vary by instance.
