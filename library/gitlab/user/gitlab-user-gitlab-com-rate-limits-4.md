---
title: "GitLab.com rate limits: Current rate limits (cont. 1)"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/gitlab_com/rate_limits
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab.com rate limits: Current rate limits (cont. 1)."
relates_to:
  - by-subject/gitlab/user/gitlab-user-gitlab-com-rate-limits.md
  - by-subject/gitlab/user/gitlab-user-gitlab-com-rate-limits-3.md
  - by-subject/gitlab/user/gitlab-user-gitlab-com-rate-limits-5.md
---

# GitLab.com rate limits

> Source: https://docs.gitlab.com/user/gitlab_com/rate_limits · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab.com rate limits: Current rate limits (cont. 1).

## Current rate limits (cont. 1)

| Rate limit                                                                                                    | Setting                         |
| ------------------------------------------------------------------------------------------------------------- | ------------------------------- |
| Protected paths for an IP address                                                                             | 10 requests each minute         |
| Sign-in attempts (POST /users/sign_in) for an IP address                                                    | 10 requests every 5 minutes     |
| Raw endpoint traffic for a project, commit, or file path                                                      | 300 requests each minute        |
| Unauthenticated raw endpoint traffic for a project                                                            | 800 requests each minute        |
| Unauthenticated traffic from an IP address                                                                    | 500 requests each minute        |
| Authenticated API traffic for a user                                                                          | 2,000 requests each minute      |
| Authenticated non-API HTTP traffic for a user                                                                 | 1,000 requests each minute      |
| Authenticated Git HTTPS traffic for a user                                                                    | 10,000 requests each minute     |
| Unauthenticated Git HTTPS traffic from an IP address                                                          | 15,000 requests each minute     |
| Git SSH operations for a user, project, and Git command                                                       | 600 operations each minute      |
| All traffic from an IP address                                                                                | 2,000 requests each minute      |

## Current rate limits (cont. 2)

| Rate limit                                                                                                    | Setting                         |
| ------------------------------------------------------------------------------------------------------------- | ------------------------------- |
| Issue creation                                                                                                | 200 requests each minute        |
| Project creation (POST /api/v4/projects and UI) for a user                                                  | 200 requests each day           |
| Group creation (POST /api/v4/groups and UI) for a user                                                      | 200 requests each day           |
| Note creation on issues and merge requests                                                                    | 60 requests each minute         |
| Advanced, project, or group search API for an IP address                                                      | 100 requests each minute        |
| Advanced, project, or group search API for a user                                                             | 100 requests each minute        |
| GitLab Pages requests for an IP address                                                                       | 1,000 requests every 50 seconds |
| GitLab Pages requests for a GitLab Pages domain                                                               | 5,000 requests every 10 seconds |
| GitLab Pages TLS connections for an IP address                                                                | 1,000 requests every 50 seconds |
| GitLab Pages TLS connections for a GitLab Pages domain                                                        | 400 requests every 10 seconds   |
| [GitLab Pages custom domain creation](https://docs.gitlab.com/administration/settings/pages_domain_rate_limits.md) for a user   | 50 domains each day             |
