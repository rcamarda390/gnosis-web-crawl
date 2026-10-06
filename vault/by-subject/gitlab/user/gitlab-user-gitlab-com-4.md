---
title: "GitLab.com settings: CI/CD (cont. 3)"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/gitlab_com
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use GitLab.com settings: CI/CD (cont. 3)."
relates_to: ["gitlab-user-gitlab-com", "gitlab-user-gitlab-com-3", "gitlab-user-gitlab-com-5"]
---

# GitLab.com settings

> Source: https://docs.gitlab.com/user/gitlab_com · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use GitLab.com settings: CI/CD (cont. 3).

## CI/CD (cont. 3)

| Setting                                                                          | GitLab.com                                                                                                 | Default (GitLab Self-Managed) |
|----------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------|-------------------------------|
| Maximum test cases for each [unit test report](../../ci/testing/unit_test_reports.md) | `500000`                                                                                              | Unlimited.                    |
| Maximum registered runners                                                       | Free tier: `50` for each group and `50`for each project<br/>All paid tiers: `1000` for each group and `1000` for each project | See [Number of registered runners for each scope](../../administration/cicd/limits.md#number-of-registered-runners-for-groups-and-projects). |
| Limit of dotenv variables                                                        | Free tier: `50`<br>Premium tier: `100`<br>Ultimate tier: `150`                                             | See [Limit dotenv variables](../../administration/cicd/limits.md#limit-dotenv-variables). |
| Maximum downstream pipeline trigger rate (for a given project, user, and commit) | `350` each minute                                                                                          | See [Maximum downstream pipeline trigger rate](../../administration/cicd/limits.md#limit-downstream-pipeline-trigger-rate). |
| Maximum pipeline cancellation rate per pipeline (for a given user) | `5` each minute   | See [Pipeline cancellation rate limits](../../administration/cicd/limits.md#pipeline-cancellation-rate-limits). |

## CI/CD (cont. 4)

| Setting                                                                          | GitLab.com                                                                                                 | Default (GitLab Self-Managed) |
|----------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------|-------------------------------|
| Maximum pipeline cancellation rate per project (for a given user)  | `120` each minute | See [Pipeline cancellation rate limits](../../administration/cicd/limits.md#pipeline-cancellation-rate-limits). |
| Maximum pipeline retry rate per pipeline (for a given user) | `5` each minute   | See [Pipeline retry rate limits](../../administration/cicd/limits.md#pipeline-retry-rate-limits). |
| Maximum pipeline retry rate per project (for a given user)  | `200` each minute | See [Pipeline retry rate limits](../../administration/cicd/limits.md#pipeline-retry-rate-limits). |
| Maximum job retry rate per job (for a given user)                                | `3` each minute                                                                                            | See [Job retry and manual job run rate limits](../../administration/cicd/limits.md#job-retry-and-manual-job-run-rate-limits). |
| Maximum job retry rate per project (for a given user)                            | `320` each minute                                                                                          | See [Job retry and manual job run rate limits](../../administration/cicd/limits.md#job-retry-and-manual-job-run-rate-limits). |
| Maximum manual job run rate per job (for a given user)                           | `3` each minute                                                                                            | See [Job retry and manual job run rate limits](../../administration/cicd/limits.md#job-retry-and-manual-job-run-rate-limits). |
