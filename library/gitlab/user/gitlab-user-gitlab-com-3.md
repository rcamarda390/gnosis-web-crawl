---
title: "GitLab.com settings: CI/CD"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/gitlab_com
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab.com settings: CI/CD."
relates_to:
  - by-subject/gitlab/user/gitlab-user-gitlab-com.md
  - by-subject/gitlab/user/gitlab-user-gitlab-com-2.md
  - by-subject/gitlab/user/gitlab-user-gitlab-com-4.md
---

# GitLab.com settings

> Source: https://docs.gitlab.com/user/gitlab_com · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab.com settings: CI/CD.

## CI/CD

GitLab.com uses these [GitLab CI/CD](by-subject/gitlab/general/gitlab-ci.md) settings.
Any settings or feature limits not listed here use the defaults listed in
the related documentation:

| Setting                                                                          | GitLab.com                                                                                                 | Default (GitLab Self-Managed) |
|----------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------|-------------------------------|
| Artifacts maximum size (compressed)                                              | 1 GB                                                                                                       | See [Maximum artifacts size](https://docs.gitlab.com/administration/cicd/limits.md#maximum-artifacts-size). |
| Artifacts [expiry time](by-subject/gitlab/ci/gitlab-ci-yaml.md)              | 30 days unless otherwise specified                                                                         | See [Default artifacts expiration](https://docs.gitlab.com/administration/settings/continuous_integration.md#set-default-artifacts-expiration). Artifacts created before June 22, 2020 have no expiry. |
| Security scan [finding](https://docs.gitlab.com/application_security/detect/security_scanning_results.md) retention   | 30 days                                                                                                    | See [Security scan retention period](https://docs.gitlab.com/administration/settings/security_and_compliance.md#security-scan-retention-period). |
| Scheduled Pipeline Cron                                                          | */5 * * * *                                                                                              | See [Pipeline schedules advanced configuration](https://docs.gitlab.com/administration/cicd/limits.md#maximum-scheduled-pipeline-frequency). |

## CI/CD (cont. 1)

| Setting                                                                          | GitLab.com                                                                                                 | Default (GitLab Self-Managed) |
|----------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------|-------------------------------|
| Maximum jobs in a single pipeline                                                | 500 for Free tier, 1000 for all trial tiers, 1500 for Premium, and 2000 for Ultimate.              | See [Maximum number of jobs in a pipeline](https://docs.gitlab.com/administration/cicd/limits.md#maximum-number-of-jobs-in-a-pipeline). |
| Maximum jobs in active pipelines                                                 | 500 for Free tier, 1000 for all trial tiers, 20000 for Premium, and 60000 for Ultimate.            | See [Number of jobs in active pipelines](https://docs.gitlab.com/administration/cicd/limits.md#number-of-jobs-in-active-pipelines). |
| Maximum CI/CD subscriptions to a project                                         | 2                                                                                                        | See [Number of CI/CD subscriptions to a project](https://docs.gitlab.com/administration/cicd/limits.md#number-of-cicd-subscriptions-to-a-project). |
| Maximum number of pipeline triggers in a project                                 | 25000                                                                                                    | See [Limit the number of pipeline triggers](https://docs.gitlab.com/administration/cicd/limits.md#limit-the-number-of-pipeline-triggers). |
| Maximum pipeline schedules in projects                                           | 10 for Free tier, 50 for all paid tiers                                                                | See [Number of pipeline schedules](https://docs.gitlab.com/administration/cicd/limits.md#number-of-pipeline-schedules). |
