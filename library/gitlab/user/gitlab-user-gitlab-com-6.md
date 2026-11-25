---
title: "GitLab.com settings: CI/CD (cont. 6)"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/gitlab_com
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab.com settings: CI/CD (cont. 6)."
relates_to:
  - by-subject/gitlab/user/gitlab-user-gitlab-com.md
  - by-subject/gitlab/user/gitlab-user-gitlab-com-5.md
  - by-subject/gitlab/user/gitlab-user-gitlab-com-7.md
---

# GitLab.com settings

> Source: https://docs.gitlab.com/user/gitlab_com · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab.com settings: CI/CD (cont. 6).

## CI/CD (cont. 6)

| Setting                                                                          | GitLab.com                                                                                                 | Default (GitLab Self-Managed) |
|----------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------|-------------------------------|
| Maximum pipeline deletion rate per pipeline (for a given user) | 5 each minute   | See [Pipeline deletion rate limits](https://docs.gitlab.com/administration/cicd/limits.md#pipeline-deletion-rate-limits). |
| Maximum pipeline deletion rate per project (for a given user)  | 400 each minute | See [Pipeline deletion rate limits](https://docs.gitlab.com/administration/cicd/limits.md#pipeline-deletion-rate-limits). |
| Maximum job erasure rate per job (for a given user)                              | 5 each minute                                                                                            | See [Job erasure rate limits](https://docs.gitlab.com/administration/cicd/limits.md#job-erasure-rate-limits). |
| Maximum job erasure rate per project (for a given user)                          | 400 each minute                                                                                          | See [Job erasure rate limits](https://docs.gitlab.com/administration/cicd/limits.md#job-erasure-rate-limits). |
| Maximum job cancellation rate per job (for a given user)                         | 5 each minute                                                                                            | See [Job cancellation rate limits](https://docs.gitlab.com/administration/cicd/limits.md#job-cancellation-rate-limits). |
| Maximum job cancellation rate per project (for a given user)                     | 150 each minute                                                                                          | See [Job cancellation rate limits](https://docs.gitlab.com/administration/cicd/limits.md#job-cancellation-rate-limits). |

## CI/CD (cont. 7)

| Setting                                                                          | GitLab.com                                                                                                 | Default (GitLab Self-Managed) |
|----------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------|-------------------------------|
| Maximum runner job list rate filtered by completed status (for a given user) | 330 each minute | See [Runner job list rate limits](https://docs.gitlab.com/administration/cicd/limits.md#runner-job-list-rate-limits). |
| Maximum runner job list rate filtered to user projects (for a given user) | 330 each minute | See [Runner job list rate limits for user projects](https://docs.gitlab.com/administration/cicd/limits.md#runner-job-list-rate-limits-for-user-projects). |
| Maximum runner managers listed (for a given user) | 300000 each minute | See [Runner manager list rate limits](https://docs.gitlab.com/administration/cicd/limits.md#runner-manager-list-rate-limits). |
| Maximum number of downstream pipelines in a pipeline's hierarchy tree            | 1000                                                                                                     | See [Limit pipeline hierarchy size](https://docs.gitlab.com/administration/cicd/limits.md#limit-pipeline-hierarchy-size). |
| Maximum number of pipeline creation requests per project, commit, and user (per minute) | 25                                                                                                | See [pipeline creation rate limits](https://docs.gitlab.com/administration/cicd/limits.md#pipeline-creation-rate-limits). |
