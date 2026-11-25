---
title: "Configuring runners"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/runners/configure_runners
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Configuring runners."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-runners-configure-runners-2.md
---

# Configuring runners

> Source: https://docs.gitlab.com/ci/runners/configure_runners · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Configuring runners.

- Tier: Free, Premium, Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

This document describes how to configure runners in the GitLab UI.

If you need to configure runners on the machine where you installed GitLab Runner, see
[the GitLab Runner documentation](https://docs.gitlab.com/runner/configuration/).

## Set the maximum job timeout

You can specify a maximum job timeout for each runner to prevent projects
with longer job timeouts from using the runner. The maximum job timeout is
used if it is shorter than the job timeout defined in the project:

| Runner timeout | Project timeout | Job times out after |
|----------------|------------------|----------------------|
| 24 hours       | 2 hours          | 2 hours              |
| Not configured | 2 hours          | 2 hours              |
| 30 minutes     | 2 hours          | 30 minutes           |

To set a runner's maximum timeout, set the maximum_timeout parameter in the REST API endpoint [PUT /runners/:id](https://docs.gitlab.com/api/runners.md#update-runners-details).

## For an instance runner

Prerequisites:

- You must be an administrator.

You can override the job timeout for instance runners on GitLab Self-Managed.

On GitLab.com, you cannot override the job timeout for GitLab hosted instance runners and must use the [project defined timeout](https://docs.gitlab.com/ci/pipelines/settings.md#set-a-limit-for-how-long-jobs-can-run) instead.

To set the maximum job timeout:

1. In the upper-right corner, select.
1. In the left sidebar, select >.
1. To the right of the runner you want to edit, select .
1. In the field, enter a value in seconds. The minimum value is 600 seconds (10 minutes).
1. Select.

## For a group runner

Prerequisites:

- You must have the Owner role for the group.

To set the maximum job timeout:

1. In the top bar, select and find your group.
1. In the left sidebar, select >.
1. To the right of the runner you want to edit, select .
1. In the field, enter a value in seconds. The minimum value is 600 seconds (10 minutes).
1. Select.

## For a project runner

Prerequisites:

- You must have the Owner role for the project.

To set the maximum job timeout:

1. In the top bar, select and find your project.
1. In the left sidebar, select >.
1. Expand.
1. To the right of the runner you want to edit, select .
1. In the field, enter a value in seconds. The minimum value is 600 seconds (10 minutes). If not defined, the [job timeout for the project](https://docs.gitlab.com/ci/pipelines/settings.md#set-a-limit-for-how-long-jobs-can-run) is used instead.
1. Select.

## Set script and after_script timeouts

To control the amount of time script and after_script runs before it terminates, specify a timeout value in the .gitlab-ci.yml file.

For example, you can specify a timeout to terminate a long-running script early. This ensures artifacts and caches can still be uploaded
before the [job timeout](https://docs.gitlab.com/ci/pipelines/settings.md#set-a-limit-for-how-long-jobs-can-run) is exceeded.
The timeout values for script and after_script must be less than the job timeout.

- To set a timeout for script, use the job variable RUNNER_SCRIPT_TIMEOUT.
- To set a timeout for after_script, and override the default of 5 minutes, use the job variable RUNNER_AFTER_SCRIPT_TIMEOUT.

Both of these variables accept [Go's duration format](https://pkg.go.dev/time#ParseDuration) (for example, 40s, 1h20m, 2h 4h30m30s).

For example:

```yaml
job-with-script-timeouts:
  variables:
    RUNNER_SCRIPT_TIMEOUT: 15m
    RUNNER_AFTER_SCRIPT_TIMEOUT: 10m
  script:
    - "I am allowed to run for min(15m, remaining job timeout)."
  after_script:
    - "I am allowed to run for min(10m, remaining job timeout)."

job-artifact-upload-on-timeout:
  timeout: 1h                           # set job timeout to 1 hour
  variables:
     RUNNER_SCRIPT_TIMEOUT: 50m         # only allow script to run for 50 minutes
  script:
    - long-running-process > output.txt # will be terminated after 50m

  artifacts: # artifacts will have roughly ~10m to upload
    paths:
      - output.txt
    when: on_failure # on_failure because script termination after a timeout is treated as a failure
```
