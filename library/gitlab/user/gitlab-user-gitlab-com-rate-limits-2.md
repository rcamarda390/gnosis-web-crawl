---
title: "GitLab.com rate limits: Rate limits by plan (cont. 2)"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/gitlab_com/rate_limits
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab.com rate limits: Rate limits by plan (cont. 2)."
relates_to:
  - by-subject/gitlab/user/gitlab-user-gitlab-com-rate-limits.md
  - by-subject/gitlab/user/gitlab-user-gitlab-com-rate-limits-3.md
---

# GitLab.com rate limits

> Source: https://docs.gitlab.com/user/gitlab_com/rate_limits · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab.com rate limits: Rate limits by plan (cont. 2).

## Rate limits by plan (cont. 2)

These requests stay subject to the current limits. The GitLab for Slack
app also has its own limit for an IP address of 1,000 requests each hour and 100 requests each
minute.

## Sustained limits

| Rate limit                                 | Free            | Premium          | Ultimate         |
| ------------------------------------------ | --------------- | ---------------- | ---------------- |
| Authenticated traffic for a user           | 5,000 each hour | 15,000 each hour | 25,000 each hour |
| Traffic for a top-level group              | 5,000 each hour | Not yet confirmed | Not yet confirmed |
| Unauthenticated traffic from an IP address | 60 each hour    | 60 each hour     | 60 each hour     |

## Burst limits

| Rate limit                       | Free                                              | Premium           | Ultimate           |
| -------------------------------- | ------------------------------------------------- | ----------------- | ------------------ |
| Authenticated traffic for a user | 100 each minute, 300 for web traffic[^free-burst] | 1,250 each minute | 2,000 each minute  |
| Traffic for a top-level group    | 400 each minute                                   | 5,000 each minute | 10,000 each minute |

[^free-burst]: In Free, the burst limit for a user is counted separately for each kind of traffic:

    - Web traffic: 300 requests each minute. Web traffic is what your browser sends while
      you use GitLab, such as page loads and the GraphQL queries the pages make.
    - Avatars, the web app manifest, and files attached to issues, merge requests, comments,
      and wiki pages: 300 requests each minute.
    - API traffic: 100 requests each minute.
    - Git over HTTPS, Git LFS, and dependency proxy traffic: 100 requests each minute, shared.

## When you exceed a limit

When a request is rate limited, GitLab responds with a 429 Too Many Requests status code. Wait
before you attempt the request again.

Responses to throttled requests include a Retry-After header that tells you how many seconds
remain until your quota resets, and a RateLimit-ResetTime header with the same information as a
date and time. For project and group creation limits, the window is 24 hours, so Retry-After
can be up to 86,400 seconds. All responses, throttled or not, include RateLimit-Limit,
RateLimit-Remaining, and related headers that you can use to track your usage before you reach
a limit. For the full
list, see
[response headers](https://docs.gitlab.com/administration/settings/user_and_ip_rate_limits.md#response-headers).

To handle limits correctly:

- Wait for the duration given in Retry-After before you retry.
- Back off exponentially if you continue to be throttled.
- Monitor RateLimit-Remaining and slow down before you exhaust your quota.

Rate limiting responses for the Projects, Groups, and Users APIs do not include informational
headers. Response headers also do not reflect some other limits, so you can receive a 429
response even when the headers on your previous response showed remaining quota.

## If you need more headroom

If you reach a limit regularly, you have several options, from least to most committed:

1. Optimize how you use the API. Batch requests, cache responses, use pagination, and honor the
   Retry-After header. Most usage stays below the limits.
1. Authenticate your requests. Anonymous traffic receives the lowest allowance. Authenticating
   with a [personal access token, an OAuth token, or a CI/CD job token](https://docs.gitlab.com/api/rest/authentication.md)
   gives you your plan's full limits.
1. Upgrade your plan. Premium and Ultimate carry higher limits.

Advanced Capacity will provide the option to raise the limits for a top-level group.
