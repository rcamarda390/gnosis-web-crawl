---
title: "GitLab.com rate limits: Current rate limits (cont. 3)"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/gitlab_com/rate_limits
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab.com rate limits: Current rate limits (cont. 3)."
relates_to:
  - by-subject/gitlab/user/gitlab-user-gitlab-com-rate-limits.md
  - by-subject/gitlab/user/gitlab-user-gitlab-com-rate-limits-4.md
  - by-subject/gitlab/user/gitlab-user-gitlab-com-rate-limits-6.md
---

# GitLab.com rate limits

> Source: https://docs.gitlab.com/user/gitlab_com/rate_limits · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab.com rate limits: Current rate limits (cont. 3).

## Current rate limits (cont. 3)

| Rate limit                                                                                                    | Setting                         |
| ------------------------------------------------------------------------------------------------------------- | ------------------------------- |
| GitLab Pages custom domain verification for a user                                                            | 5 requests each minute          |
| Pipeline creation requests for a project, user, or commit                                                     | 25 requests each minute         |
| Pipeline creation requests for a user                                                                         | 2,000 requests each minute      |
| [CI Lint](https://docs.gitlab.com/ci/yaml/lint.md) requests for a user                                                          | 400 requests each minute        |
| Alert integration endpoint requests for a project                                                             | 3,600 requests every hour       |
| GitLab Duo aiAction requests                                                                                | 160 requests every 8 hours      |
| [Pull mirroring](https://docs.gitlab.com/user/project/repository/mirror/pull.md) intervals                                              | 5 minutes                       |
| API requests from a user to /api/v4/users/:id                                                               | 300 requests every 10 minutes   |
| GitLab package hosting system requests for an IP address                                                      | 1,000 requests each minute      |
| [Virtual registry](https://docs.gitlab.com/user/packages/virtual_registry/_index.md) requests for an IP address and top-level group     | 4,000 requests every 15 seconds |
| Rejected virtual registry package requests for an IP address                                                  | 4,000 requests every 15 seconds |

## Current rate limits (cont. 4)

| Rate limit                                                                                                    | Setting                         |
| ------------------------------------------------------------------------------------------------------------- | ------------------------------- |
| Repository files API requests (GET /api/v4/projects/:id/repository/files/*) for an IP address and file path | 500 requests each minute        |
| User followers requests (/api/v4/users/:id/followers)                                                       | 100 requests each minute        |
| User following requests (/api/v4/users/:id/following)                                                       | 100 requests each minute        |
| User status requests (/api/v4/users/:user_id/status)                                                        | 240 requests each minute        |
| User SSH keys requests (/api/v4/users/:user_id/keys)                                                        | 120 requests each minute        |
| Single SSH key requests (/api/v4/users/:id/keys/:key_id)                                                    | 120 requests each minute        |
| User GPG keys requests (/api/v4/users/:id/gpg_keys)                                                         | 120 requests each minute        |
| Single GPG key requests (/api/v4/users/:id/gpg_keys/:key_id)                                                | 120 requests each minute        |
| User projects requests (/api/v4/users/:user_id/projects)                                                    | 300 requests each minute        |
| User contributed projects requests (/api/v4/users/:user_id/contributed_projects)                            | 100 requests each minute        |
| User starred projects requests (/api/v4/users/:user_id/starred_projects)                                    | 100 requests each minute        |
