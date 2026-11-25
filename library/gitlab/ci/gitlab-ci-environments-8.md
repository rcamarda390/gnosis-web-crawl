---
title: "Environments: Stop an environment without running the on_stop action"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/environments
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Environments: Stop an environment without running the on_stop action."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-environments.md
  - by-subject/gitlab/ci/gitlab-ci-environments-7.md
  - by-subject/gitlab/ci/gitlab-ci-environments-9.md
---

# Environments

> Source: https://docs.gitlab.com/ci/environments · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Environments: Stop an environment without running the on_stop action.

## Stop an environment without running the on_stop action

- option in the UI [introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/432937) in GitLab 19.5.

You can force stop an environment to skip its [on_stop](by-subject/gitlab/ci/gitlab-ci-yaml.md) action.
Use this option to:

- Delete many environments without using [compute quota](https://docs.gitlab.com/pipelines/compute_minutes.md) to run their stop jobs.
- Recover an environment that's stuck in the stopping state. This can happen, for example, when
  the source branch is deleted before an auto_stop_in timer triggers the stop job.

Force stopping an environment marks it as stopped immediately and moves it to the tab.
GitLab doesn't run or wait for the on_stop job, so the cleanup steps in that job don't run.
You must do this cleanup yourself. GitLab still deletes
[GitLab-managed Kubernetes resources](https://docs.gitlab.com/user/clusters/agent/managed_kubernetes_resources.md#resource-lifecycle-management)
that use delete_resources: on_stop.

A forced stop doesn't cancel an on_stop job that is already pending or running. If the job
finishes later, the environment stays stopped. To prevent the job from running, cancel it manually.

Prerequisites:

- To force stop an unprotected environment, you must have at least the Developer role.
- To force stop a protected environment, you must be allowed to deploy to the environment.

To force stop an environment in the GitLab UI:

1. In the top bar, select and find your project.
1. In the left sidebar, select >.
1. If the environment is available and has an on_stop action defined:
   1. Next to the environment, select .
   1. On the confirmation dialog, select the checkbox.
   1. Select.
1. If the environment is stuck in the stopping state:
   1. Next to the environment, select >.
   1. On the confirmation dialog, select.
      Alternatively, on the environment details page, select.

You can also force stop an environment by using the
[stop an environment API](https://docs.gitlab.com/api/environments.md#stop-an-environment) with the parameter
force=true.

## Delete an environment

Delete an environment when you want to remove it and all its deployments.

Prerequisites:

- You must have the Developer, Maintainer, or Owner role.
- You must stop the environment before it can be deleted.

To delete an environment:

1. In the top bar, select and find your project.
1. In the left sidebar, select >.
1. Select the tab.
1. Next to the environment you want to delete, select >.
1. On the confirmation dialog, select.

## Access an environment for preparation or verification purposes

- [Updated](https://gitlab.com/gitlab-org/gitlab/-/issues/437133) to reset auto_stop_in for prepare and access actions in GitLab 17.7.

You can define a job that accesses an environment for various purposes, such as verification or preparation. This
effectively bypasses deployment creation, so that you can adjust your CD workflow more accurately.

To do so, add either action: prepare, action: verify, or action: access to the environment section of your job:

```yaml
build:
  stage: build
  script:
    - echo "Building the app"
  environment:
    name: staging
    action: prepare
    url: https://staging.example.com
```

This gives you access to environment-scoped variables, and can be used to protect builds from unauthorized access. Also,
it's effective to avoid the [prevent outdated deployment jobs](https://docs.gitlab.com/ci/deployment_safety.md#prevent-outdated-deployment-jobs) feature.

If an environment is configured to stop after a certain time period, jobs with the access or prepare
action resets the scheduled stop time. The [environment:auto_stop_in](by-subject/gitlab/ci/gitlab-ci-yaml.md)
from the most recent successful deployment job to the environment is used when resetting the scheduled time.
For example, if the most recent deployment used auto_stop_in: 1 week and is later accessed by a job with
action: access, the environment is rescheduled to stop one week from the completion of the accessing job.

To access an environment without changing the scheduled stop time, use the verify action.
