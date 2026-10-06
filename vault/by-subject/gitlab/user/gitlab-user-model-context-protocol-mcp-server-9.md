---
title: "GitLab MCP server: Rate limits"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/model_context_protocol/mcp_server
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use GitLab MCP server: Rate limits."
relates_to: ["gitlab-user-model-context-protocol-mcp-server", "gitlab-user-model-context-protocol-mcp-server-8"]
---

# GitLab MCP server

> Source: https://docs.gitlab.com/user/model_context_protocol/mcp_server · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use GitLab MCP server: Rate limits.

## Rate limits

{{< details >}}

- Tier: Free, Premium, Ultimate
- Offering: GitLab.com

{{< /details >}}

{{< history >}}

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/629883) in GitLab 19.5 [with feature flags](../../administration/feature_flags/_index.md) named `rate_limiter_mcp_limits_free_info`, `rate_limiter_mcp_limits_free_enforce`, `rate_limiter_mcp_limits_premium_info`, `rate_limiter_mcp_limits_premium_enforce`, `rate_limiter_mcp_limits_ultimate_info`, and `rate_limiter_mcp_limits_ultimate_enforce`. Disabled by default.

{{< /history >}}

> [!flag]
> The availability of this feature is controlled by a feature flag. For more information, see the history.

Requests to the MCP server endpoint, `POST /api/v4/mcp`, are limited for each user by the plan of
their namespace:

| Plan     | Limit            |
| -------- | ---------------- |
| Free     | 60 each minute   |
| Premium  | 600 each minute  |
| Ultimate | 600 each minute  |

These limits apply for each user, not for each client or token. A user who connects several MCP
clients shares one allowance across all of them.

MCP server requests also count toward the
[GitLab.com rate limits](../gitlab_com/rate_limits.md) that apply to all traffic, so a request can
reach either limit. The MCP server limit is the lower of the two for every plan.

When you exceed the limit, GitLab returns `429 Too Many Requests` with the
[standard rate limit headers](../../administration/settings/user_and_ip_rate_limits.md#response-headers),
including `Retry-After` and `RateLimit-Reset`. `RateLimit-Name` identifies which limit you reached.

A rate limit on the GitLab API endpoint behind a tool is reported differently. For that case, see
[the `rate_limited` tool result](mcp_server_troubleshooting.md#error-rate_limited-tool-result).

## Rate limits (cont. 1)

On GitLab Self-Managed and GitLab Dedicated, an administrator sets a single MCP server limit for
the instance. For more information, see
[user and IP rate limits](../../administration/settings/user_and_ip_rate_limits.md).

## Supported MCP protocol versions

The GitLab MCP server negotiates the protocol version in the `initialize` request.
If the client requests a version that the server does not support, the server returns
a JSON-RPC error that lists the supported versions.

| Protocol version | Support |
|------------------|---------|
| `2025-11-25`     | Supported. The server also answers with this version when a client asks for a newer version. |
| `2025-06-18`     | Supported. |
| `2025-03-26`     | Supported. |
| `2026-07-28`     | Accepted in the `initialize` request only. The server answers with `2025-11-25`, because it does not implement the stateless features of this version yet. For progress, see [issue 627825](https://gitlab.com/gitlab-org/gitlab/-/work_items/627825). |

GitLab continues to support a protocol version after the MCP specification deprecates it.
The removal of a protocol version is a breaking change.
GitLab announces the removal in the [deprecations and removals](../../update/deprecations.md) page
before the version is removed.

## Related topics

- [MCP servers in the AI Catalog](../gitlab_duo/model_context_protocol/ai_catalog_mcp_servers.md)
