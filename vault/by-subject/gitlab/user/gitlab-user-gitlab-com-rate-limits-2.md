---
title: "GitLab.com rate limits: Burst limits"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/gitlab_com/rate_limits
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use GitLab.com rate limits: Burst limits."
relates_to: ["gitlab-user-gitlab-com-rate-limits", "gitlab-user-gitlab-com-rate-limits-3"]
---

# GitLab.com rate limits

> Source: https://docs.gitlab.com/user/gitlab_com/rate_limits · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use GitLab.com rate limits: Burst limits.

## Burst limits

| Rate limit                       | Free            | Premium           | Ultimate          |
| -------------------------------- | --------------- | ----------------- | ----------------- |
| Authenticated traffic for a user | 100 each minute | 1,250 each minute | 2,000 each minute |

## When you exceed a limit

When a request is rate limited, GitLab responds with a `429 Too Many Requests` status code. Wait
before you attempt the request again.

Responses to throttled requests include a `Retry-After` header that tells you how many seconds
remain until your quota resets, and a `RateLimit-ResetTime` header with the same information as a
date and time. For project and group creation limits, the window is 24 hours, so `Retry-After`
can be up to 86,400 seconds. All responses, throttled or not, include `RateLimit-Limit`,
`RateLimit-Remaining`, and related headers that you can use to track your usage before you reach
a limit. For the full
list, see
[response headers](../../administration/settings/user_and_ip_rate_limits.md#response-headers).

To handle limits correctly:

- Wait for the duration given in `Retry-After` before you retry.
- Back off exponentially if you continue to be throttled.
- Monitor `RateLimit-Remaining` and slow down before you exhaust your quota.

Rate limiting responses for the Projects, Groups, and Users APIs do not include informational
headers. Response headers also do not reflect some other limits, so you can receive a `429`
response even when the headers on your previous response showed remaining quota.

## If you need more headroom

If you reach a limit regularly, you have several options, from least to most committed:

1. Optimize how you use the API. Batch requests, cache responses, use pagination, and honor the
   `Retry-After` header. Most usage stays below the limits.
1. Authenticate your requests. Anonymous traffic receives the lowest allowance. Authenticating
   with a [personal access token, an OAuth token, or a CI/CD job token](../../api/rest/authentication.md)
   gives you your plan's full limits.
1. Upgrade your plan. Premium and Ultimate carry higher limits.

For sustained needs above your plan's limits, an option to purchase additional headroom is in
design. Details are published closer to availability.

## Current rate limits

These limits are in effect on GitLab.com today, and they continue to apply after
[rate limits by plan](#rate-limits-by-plan) are introduced.

GitLab checks your plan's limits first, then the limits in this table. Whichever limit is lower
applies. A limit in this table can be lower than your plan's limit, so you might reach it first.

For example, authenticated API traffic for a user is limited to 2,000 requests each minute. On
Free and Premium, the burst limit for your plan is lower, so you reach that first. On Ultimate,
the burst limit is also 2,000 requests each minute, so the two limits are the same.
