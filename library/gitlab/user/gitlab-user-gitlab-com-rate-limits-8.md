---
title: "GitLab.com rate limits: Group and project import by uploading export files"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/gitlab_com/rate_limits
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab.com rate limits: Group and project import by uploading export files."
relates_to:
  - by-subject/gitlab/user/gitlab-user-gitlab-com-rate-limits.md
  - by-subject/gitlab/user/gitlab-user-gitlab-com-rate-limits-7.md
---

# GitLab.com rate limits

> Source: https://docs.gitlab.com/user/gitlab_com/rate_limits · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab.com rate limits: Group and project import by uploading export files.

## Group and project import by uploading export files

To help avoid abuse, GitLab.com applies rate limits to:

- Project and group imports.
- Group and project exports that use files.
- Export downloads.

For more information, see:

- [Project import/export rate limits](https://docs.gitlab.com/user/project/settings/import_export.md#rate-limits).
- [Group import/export rate limits](https://docs.gitlab.com/user/project/settings/import_export.md#rate-limits-1).

## IP blocks

IP blocks can occur when GitLab.com receives unusual traffic from a single IP address that the
system views as potentially malicious. These blocks can be based on rate limit settings. After the
unusual traffic ceases, GitLab automatically releases the IP address. The release timing depends
on the type of block, as described in the following section.

If you receive a 403 Forbidden error for all requests to GitLab.com, check for any automated
processes that might be triggering a block. For assistance, contact
[GitLab Support](https://support.gitlab.com) with details, such as the affected IP address.

### Git and container registry failed authentication ban

GitLab.com responds with a 403 Forbidden status code for 15 minutes when a single IP address
sends 300 failed authentication requests in a one-minute period.

This response applies only to Git requests and container registry (/jwt/auth) requests (combined).

This limit:

- Is reset by requests that authenticate successfully. For example, 299 failed authentication
  requests followed by a successful request, followed by 299 more failed authentication requests,
  does not trigger a ban.
- Does not apply to JWT requests authenticated by gitlab-ci-token.

No response headers are provided.

Git requests over HTTPS always send an unauthenticated request first, which for private
repositories results in a 401 Unauthorized error. Git then attempts an authenticated request
with a username, password, or access token, if available. These requests might lead to a
temporary IP block if too many requests are sent simultaneously. To resolve this issue, use
[SSH keys to communicate with GitLab](https://docs.gitlab.com/user/ssh.md).

## Non-configurable limits

For more information about non-configurable rate limits used on GitLab.com, see
[non-configurable limits](https://docs.gitlab.com/rate_limits/non_configurable.md).

## Pagination response headers

For performance reasons, if a query returns more than 10,000 records,
[GitLab excludes some headers](https://docs.gitlab.com/api/rest/_index.md#pagination-response-headers).

## Protected paths throttle

If the same IP address sends more than 10 POST requests in a minute to protected paths, GitLab.com
returns a 429 Too Many Requests status code.

Protected paths include user creation, user confirmation, user sign-in, and password reset. For
the full list, see [protected paths](https://docs.gitlab.com/administration/settings/protected_paths.md).

For the headers GitLab includes on blocked requests, see
[user and IP rate limits](https://docs.gitlab.com/administration/settings/user_and_ip_rate_limits.md#response-headers).

## SSH maximum number of connections

GitLab.com defines the maximum number of concurrent, unauthenticated SSH connections by using the
[MaxStartups setting](https://man.openbsd.org/sshd_config.5#MaxStartups). If more than the
maximum number of allowed connections occur concurrently, GitLab drops the excess connections.
Users then get
[an ssh_exchange_identification error](https://docs.gitlab.com/topics/git/troubleshooting_git.md#ssh_exchange_identification-error).

## Related topics

- [GitLab.com settings](by-subject/gitlab/user/gitlab-user-gitlab-com.md)
- [Rate limits](https://docs.gitlab.com/rate_limits/_index.md)
- [GitLab MCP server rate limits](by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server.md)
- [Rate limits on Git operations](https://docs.gitlab.com/rate_limits/git.md)
- [REST API authentication](https://docs.gitlab.com/api/rest/authentication.md)
