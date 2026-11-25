---
title: "GitLab.com settings: CI/CD (cont. 4)"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/gitlab_com
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab.com settings: CI/CD (cont. 4)."
relates_to:
  - by-subject/gitlab/user/gitlab-user-gitlab-com.md
  - by-subject/gitlab/user/gitlab-user-gitlab-com-4.md
  - by-subject/gitlab/user/gitlab-user-gitlab-com-6.md
---

# GitLab.com settings

> Source: https://docs.gitlab.com/user/gitlab_com · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab.com settings: CI/CD (cont. 4).

## CI/CD (cont. 4)

| Setting                                                                          | GitLab.com                                                                                                 | Default (GitLab Self-Managed) |
|----------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------|-------------------------------|
| Maximum downstream pipeline trigger rate (for a given project, user, and commit) | 350 each minute                                                                                          | See [Maximum downstream pipeline trigger rate](https://docs.gitlab.com/administration/cicd/limits.md#limit-downstream-pipeline-trigger-rate). |
| Maximum pipeline cancellation rate per pipeline (for a given user) | 5 each minute   | See [Pipeline cancellation rate limits](https://docs.gitlab.com/administration/cicd/limits.md#pipeline-cancellation-rate-limits). |
| Maximum pipeline cancellation rate per project (for a given user)  | 120 each minute | See [Pipeline cancellation rate limits](https://docs.gitlab.com/administration/cicd/limits.md#pipeline-cancellation-rate-limits). |
| Maximum pipeline retry rate per pipeline (for a given user) | 5 each minute   | See [Pipeline retry rate limits](https://docs.gitlab.com/administration/cicd/limits.md#pipeline-retry-rate-limits). |
| Maximum pipeline retry rate per project (for a given user)  | 200 each minute | See [Pipeline retry rate limits](https://docs.gitlab.com/administration/cicd/limits.md#pipeline-retry-rate-limits). |
| Maximum pipeline schedule change rate per user | 300 each minute | See [Pipeline schedule management rate limits](https://docs.gitlab.com/administration/cicd/limits.md#pipeline-schedule-management-rate-limits). |
| Maximum pipeline trigger token change rate per user | 300 each minute | See [Pipeline trigger token management rate limits](https://docs.gitlab.com/administration/cicd/limits.md#pipeline-trigger-token-management-rate-limits). |

## CI/CD (cont. 5)

| Setting                                                                          | GitLab.com                                                                                                 | Default (GitLab Self-Managed) |
|----------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------|-------------------------------|
| Maximum merge train removal rate per user | 30 each minute | See [Merge train removal rate limits](https://docs.gitlab.com/administration/cicd/limits.md#merge-train-removal-rate-limits). |
| Maximum job retry rate per job (for a given user)                                | 3 each minute                                                                                            | See [Job retry and manual job run rate limits](https://docs.gitlab.com/administration/cicd/limits.md#job-retry-and-manual-job-run-rate-limits). |
| Maximum job retry rate per project (for a given user)                            | 320 each minute                                                                                          | See [Job retry and manual job run rate limits](https://docs.gitlab.com/administration/cicd/limits.md#job-retry-and-manual-job-run-rate-limits). |
| Maximum manual job run rate per job (for a given user)                           | 3 each minute                                                                                            | See [Job retry and manual job run rate limits](https://docs.gitlab.com/administration/cicd/limits.md#job-retry-and-manual-job-run-rate-limits). |
| Maximum manual job run rate per project (for a given user)                       | 200 each minute                                                                                          | See [Job retry and manual job run rate limits](https://docs.gitlab.com/administration/cicd/limits.md#job-retry-and-manual-job-run-rate-limits). |
