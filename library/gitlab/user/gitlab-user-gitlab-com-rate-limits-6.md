---
title: "GitLab.com rate limits: Current rate limits (cont. 5)"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/gitlab_com/rate_limits
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab.com rate limits: Current rate limits (cont. 5)."
relates_to:
  - by-subject/gitlab/user/gitlab-user-gitlab-com-rate-limits.md
  - by-subject/gitlab/user/gitlab-user-gitlab-com-rate-limits-5.md
  - by-subject/gitlab/user/gitlab-user-gitlab-com-rate-limits-7.md
---

# GitLab.com rate limits

> Source: https://docs.gitlab.com/user/gitlab_com/rate_limits · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab.com rate limits: Current rate limits (cont. 5).

## Current rate limits (cont. 5)

| Rate limit                                                                                                    | Setting                         |
| ------------------------------------------------------------------------------------------------------------- | ------------------------------- |
| Projects list requests (/api/v4/projects)                                                                   | 2,000 requests every 10 minutes |
| Unauthenticated projects list requests (/api/v4/projects) from an IP address                                | 400 requests every 10 minutes   |
| Group projects requests (/api/v4/groups/:id/projects)                                                       | 600 requests each minute        |
| Single project requests (/api/v4/projects/:id)                                                              | 400 requests each minute        |
| Groups list requests (/api/v4/groups)                                                                       | 50 requests each minute         |
| Single group requests (/api/v4/groups/:id)                                                                  | 400 requests each minute        |
| Runner jobs requests using a runner token (/api/v4/jobs/request)                                            | 2,000 requests each minute      |
| Runner jobs requests using a runner token from an IP address (/api/v4/jobs/request)                         | 2,400 requests each minute      |
| Runner job trace patch requests using a job token (/api/v4/jobs/trace)                                      | 200 requests each minute        |
| Runner jobs requests using a job token (/api/v4/jobs/*)                                                     | 200 requests each minute        |
| List all project members in a project                                                                         | 200 requests each minute        |

## Current rate limits (cont. 6)

More details are available on the rate limits for
protected paths and
[raw endpoints](https://docs.gitlab.com/administration/settings/rate_limits_on_raw_endpoints.md).

GitLab can rate-limit requests at several layers. These limits are the most
restrictive for each IP address.

## Virtual registry rate limits

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/521692) in GitLab 17.11.
- [Changed](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/227323) default limit from 1,000 to 4,000 requests every 15 seconds in GitLab 18.11.
- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/257055) a rate limit for requests that fail access checks in GitLab 19.5 [with a flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named virtual_registries_skip_authenticated_throttles. Disabled by default.

The virtual registry applies dedicated rate limits to package requests, such as Maven.
The rate limit a request counts toward depends on whether the request
passes access checks:

| Request                      | Rate limit                      | Rate limit scope               |
|------------------------------|---------------------------------|--------------------------------|
| Request passes access checks | 4,000 requests every 15 seconds | IP address and top-level group |
| Request fails access checks  | 4,000 requests every 15 seconds | IP address                     |

A request fails access checks when:

- The registry ID does not exist.
- The credentials are missing or invalid.
- The user does not have access to the registry.

Authenticated virtual registry package requests do not count toward the
authenticated API traffic limit for a user or the rate limits by plan.
The virtual registry rate limit applies instead.

The per-user exemption and the limit for requests that fail access checks
apply to package requests only, not to container virtual registry requests.

When you go over either limit, GitLab returns a 429 Too Many Requests error.
The protected paths throttle still applies.
