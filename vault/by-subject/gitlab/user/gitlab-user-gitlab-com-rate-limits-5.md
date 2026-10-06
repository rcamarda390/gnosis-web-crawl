---
title: "GitLab.com rate limits: Current rate limits (cont. 5)"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/gitlab_com/rate_limits
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use GitLab.com rate limits: Current rate limits (cont. 5)."
relates_to: ["gitlab-user-gitlab-com-rate-limits", "gitlab-user-gitlab-com-rate-limits-4", "gitlab-user-gitlab-com-rate-limits-6"]
---

# GitLab.com rate limits

> Source: https://docs.gitlab.com/user/gitlab_com/rate_limits · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use GitLab.com rate limits: Current rate limits (cont. 5).

## Current rate limits (cont. 5)

| Rate limit                                                                                                    | Setting                         |
| ------------------------------------------------------------------------------------------------------------- | ------------------------------- |
| Single group requests (`/api/v4/groups/:id`)                                                                  | 400 requests each minute        |
| Runner jobs requests using a runner token (`/api/v4/jobs/request`)                                            | 2,000 requests each minute      |
| Runner jobs requests using a runner token from an IP address (`/api/v4/jobs/request`)                         | 2,400 requests each minute      |
| Runner job trace patch requests using a job token (`/api/v4/jobs/trace`)                                      | 200 requests each minute        |
| Runner jobs requests using a job token (`/api/v4/jobs/*`)                                                     | 200 requests each minute        |
| List all project members in a project                                                                         | 200 requests each minute        |

More details are available on the rate limits for
[protected paths](#protected-paths-throttle) and
[raw endpoints](../../administration/settings/rate_limits_on_raw_endpoints.md).

GitLab can rate-limit requests at several layers. These limits are the most
restrictive for each IP address.

## Service Desk email rate limit

GitLab.com limits by plan the number of outbound Service Desk notification emails
a top-level group can send each hour and each day:

| Plan                                   | Hourly limit | Daily limit |
| -------------------------------------- | ------------ | ----------- |
| Free, Premium trial, Ultimate trial    | 100          | 700         |
| Open Source                            | 1,500        | 10,000      |
| Premium                                | 5,000        | 50,000      |
| Ultimate, Ultimate trial paid customer | Unlimited    | Unlimited   |

For details, see
[Service Desk email rate limit](../../administration/instance_limits.md#service-desk-email-rate-limit).

## Group and project import by uploading export files

To help avoid abuse, GitLab.com applies rate limits to:

- Project and group imports.
- Group and project exports that use files.
- Export downloads.

For more information, see:

- [Project import/export rate limits](../project/settings/import_export.md#rate-limits).
- [Group import/export rate limits](../project/settings/import_export.md#rate-limits-1).
