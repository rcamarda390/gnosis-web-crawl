---
title: "GitLab MCP server: Rate limits"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/model_context_protocol/mcp_server
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab MCP server: Rate limits."
relates_to:
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server.md
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-10.md
  - by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-12.md
---

# GitLab MCP server

> Source: https://docs.gitlab.com/user/model_context_protocol/mcp_server · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab MCP server: Rate limits.

## Rate limits

- Tier: Free, Premium, Ultimate
- Offering: GitLab.com

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/629883) in GitLab 19.5 [with feature flags](https://docs.gitlab.com/administration/feature_flags/_index.md) named rate_limiter_mcp_limits_free_info, rate_limiter_mcp_limits_free_enforce, rate_limiter_mcp_limits_premium_info, rate_limiter_mcp_limits_premium_enforce, rate_limiter_mcp_limits_ultimate_info, and rate_limiter_mcp_limits_ultimate_enforce. Disabled by default.
- Hourly limits [introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/264022) in GitLab 19.6 [with feature flags](https://docs.gitlab.com/administration/feature_flags/_index.md) named rate_limiter_mcp_sustained_limits_free_info, rate_limiter_mcp_sustained_limits_free_enforce, rate_limiter_mcp_sustained_limits_premium_info, rate_limiter_mcp_sustained_limits_premium_enforce, rate_limiter_mcp_sustained_limits_ultimate_info, and rate_limiter_mcp_sustained_limits_ultimate_enforce. Disabled by default.
- Limits each minute [generally available](https://gitlab.com/gitlab-org/gitlab/-/issues/633216) in GitLab 19.6. Feature flags rate_limiter_mcp_limits_free_info, rate_limiter_mcp_limits_free_enforce, rate_limiter_mcp_limits_premium_info, rate_limiter_mcp_limits_premium_enforce, rate_limiter_mcp_limits_ultimate_info, and rate_limiter_mcp_limits_ultimate_enforce removed.

> [!flag]
> The availability of the limits each hour is controlled by feature flags. For more information, see the history.

Requests to the MCP server endpoint, POST /api/v4/mcp, are limited for each user by the plan of
their namespace:

| Plan     | Limit each minute | Limit each hour |
| -------- | ----------------- | --------------- |
| Free     | 60                | 3,600           |
| Premium  | 600               | 5,000           |
| Ultimate | 600               | 5,000           |

These limits apply for each user, not for each client or token. A user who connects several MCP
clients shares one allowance across all of them.

## Rate limits (cont. 1)

MCP server requests also count toward the
[GitLab.com rate limits](by-subject/gitlab/user/gitlab-user-gitlab-com-rate-limits.md) that apply to all traffic, so a request can
reach either limit. The MCP server limit is the lower of the two for every plan.

When you exceed the limit, GitLab returns 429 Too Many Requests with the
[standard rate limit headers](https://docs.gitlab.com/administration/settings/user_and_ip_rate_limits.md#response-headers),
including Retry-After and RateLimit-Reset. RateLimit-Name identifies which limit you reached.

A request rejected by the limit each minute still counts toward the limit each hour.
If a client retries without waiting after a 429 response, the client can reach the limit each
hour, and GitLab rejects its requests until that limit resets.

A rate limit on the GitLab API endpoint behind a tool is reported differently. For that case, see
[the rate_limited tool result](by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server-troubleshooting.md).

On GitLab Self-Managed and GitLab Dedicated, an administrator sets a single MCP server limit for
the instance. For more information, see
[authenticated MCP server request rate limit](https://docs.gitlab.com/administration/settings/user_and_ip_rate_limits.md#enable-authenticated-mcp-server-request-rate-limit).
