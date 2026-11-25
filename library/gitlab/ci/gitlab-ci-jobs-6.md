---
title: "CI/CD Jobs: Deployment jobs"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/jobs
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use CI/CD Jobs: Deployment jobs."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-jobs.md
  - by-subject/gitlab/ci/gitlab-ci-jobs-5.md
---

# CI/CD Jobs

> Source: https://docs.gitlab.com/ci/jobs · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-11-25 · Task: Use CI/CD Jobs: Deployment jobs.

## Deployment jobs

Deployment jobs are CI/CD jobs that use [environments](by-subject/gitlab/ci/gitlab-ci-environments.md).
A deployment job is any job that uses the environment keyword and the [start environment action](by-subject/gitlab/ci/gitlab-ci-yaml.md).
Deployment jobs do not need to be in the deploy stage. The following deploy me
job is an example of a deployment job. action: start is the default behavior and
is defined here for clarity, but you can omit it:

```yaml
deploy me:
  script:
    - deploy-to-cats.sh
  environment:
    name: production
    url: https://cats.example.com
    action: start
```

The behavior of deployment jobs can be controlled with
[deployment safety](https://docs.gitlab.com/environments/deployment_safety.md) settings like
[preventing outdated deployment jobs](https://docs.gitlab.com/environments/deployment_safety.md#prevent-outdated-deployment-jobs)
and [ensuring only one deployment job runs at a time](https://docs.gitlab.com/environments/deployment_safety.md#ensure-only-one-deployment-job-runs-at-a-time).
