---
title: "GitLab.com settings: CI/CD (cont. 2)"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/gitlab_com
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab.com settings: CI/CD (cont. 2)."
relates_to:
  - by-subject/gitlab/user/gitlab-user-gitlab-com.md
  - by-subject/gitlab/user/gitlab-user-gitlab-com-3.md
  - by-subject/gitlab/user/gitlab-user-gitlab-com-5.md
---

# GitLab.com settings

> Source: https://docs.gitlab.com/user/gitlab_com · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab.com settings: CI/CD (cont. 2).

## CI/CD (cont. 2)

| Setting                                                                          | GitLab.com                                                                                                 | Default (GitLab Self-Managed) |
|----------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------|-------------------------------|
| Maximum pipelines for each schedule                                              | 24 for Free tier, 288 for all paid tiers                                                               | See [Limit the number of pipelines created by a pipeline schedule each day](https://docs.gitlab.com/administration/cicd/limits.md#limit-the-number-of-pipelines-created-by-a-pipeline-schedule-each-day). |
| Maximum number of schedule rules defined for each security policy project        | Unlimited for all paid tiers                                                                               | See [Number of schedule rules defined for each security policy project](https://docs.gitlab.com/administration/cicd/limits.md#limit-the-number-of-schedule-rules-defined-for-security-policy-project). |
| [Pipeline archival](https://docs.gitlab.com/administration/settings/continuous_integration.md#archive-pipelines) | 1 year                                                                                       | Never. Jobs created before June 22, 2020 were archived after September 22, 2020. |
| Maximum test cases for each [unit test report](https://docs.gitlab.com/ci/testing/unit_test_reports.md) | 500000                                                                                              | Unlimited.                    |

## CI/CD (cont. 3)

| Setting                                                                          | GitLab.com                                                                                                 | Default (GitLab Self-Managed) |
|----------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------|-------------------------------|
| Maximum registered runners                                                       | Free tier: 50 for each group and 50for each project<br/>All paid tiers: 1000 for each group and 1000 for each project | See [Number of registered runners for each scope](https://docs.gitlab.com/administration/cicd/limits.md#number-of-registered-runners-for-groups-and-projects). |
| Limit of dotenv variables                                                        | Free tier: 50<br>Premium tier: 100<br>Ultimate tier: 150                                             | See [Limit dotenv variables](https://docs.gitlab.com/administration/cicd/limits.md#limit-dotenv-variables). |
| Maximum pipeline variables in a pipeline                                         | 1200                                                                                                     | See [Limit pipeline variables](https://docs.gitlab.com/administration/cicd/limits.md#limit-pipeline-variables). |
| Maximum size of a CI/CD variable value                                           | 128 KiB, or 1 MiB for file type variables                                                              | See [Limit CI/CD variable values](https://docs.gitlab.com/administration/cicd/limits.md#limit-cicd-variable-values). |
| Maximum job variables in a job                                                   | 200                                                                                                      | See [Limit job variables](https://docs.gitlab.com/administration/cicd/limits.md#limit-job-variables). |
