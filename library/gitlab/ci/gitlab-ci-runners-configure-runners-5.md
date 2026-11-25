---
title: "Configuring runners: How the runner uses tags"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/runners/configure_runners
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Configuring runners: How the runner uses tags."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-runners-configure-runners.md
  - by-subject/gitlab/ci/gitlab-ci-runners-configure-runners-4.md
  - by-subject/gitlab/ci/gitlab-ci-runners-configure-runners-6.md
---

# Configuring runners

> Source: https://docs.gitlab.com/ci/runners/configure_runners · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Configuring runners: How the runner uses tags.

## How the runner uses tags

#### Runner runs only tagged jobs

The following examples illustrate the potential impact of the runner being set
to run only tagged jobs.

Example 1:

1. The runner is configured to run only tagged jobs and has the docker tag.
1. A job that has a hello tag is executed and stuck.

Example 2:

1. The runner is configured to run only tagged jobs and has the docker tag.
1. A job that has a docker tag is executed and run.

Example 3:

1. The runner is configured to run only tagged jobs and has the docker tag.
1. A job that has no tags defined is executed and stuck.

#### Runner is allowed to run untagged jobs

The following examples illustrate the potential impact of the runner being set
to run tagged and untagged jobs.

Example 1:

1. The runner is configured to run untagged jobs and has the docker tag.
1. A job that has no tags defined is executed and run.
1. A second job that has a docker tag defined is executed and run.

Example 2:

1. The runner is configured to run untagged jobs and has no tags defined.
1. A job that has no tags defined is executed and run.
1. A second job that has a docker tag defined is stuck.

#### A runner and a job have multiple tags

The selection logic that matches the job and runner is based on the list of tags
defined in the job.

The following examples illustrate the impact of a runner and a job having multiple tags. For a runner to be
selected to run a job, it must have all of the tags defined in the job script block.

Example 1:

1. The runner is configured with the tags [docker, shell, gpu].
1. The job has the tags [docker, shell, gpu] and is executed and run.

Example 2:

1. The runner is configured with the tags [docker, shell, gpu].
1. The job has the tags [docker, shell,] and is executed and run.

Example 3:

1. The runner is configured with the tags [docker, shell].
1. The job has the tags [docker, shell, gpu] and is not executed.

## Use tags to run jobs on different platforms

You can use tags to run different jobs on different platforms. For
example, if you have an OS X runner with tag osx and a Windows runner with tag
windows, you can run a job on each platform.

Update the tags field in the .gitlab-ci.yml:

```yaml
windows job:
  stage: build
  tags:
    - windows
  script:
    - echo Hello, %USERNAME%!

osx job:
  stage: build
  tags:
    - osx
  script:
    - echo "Hello, $USER!"
```

## Use CI/CD variables in tags

In the .gitlab-ci.yml file, use [CI/CD variables](by-subject/gitlab/ci/gitlab-ci-variables.md) with tags for dynamic runner selection:

```yaml
variables:
  KUBERNETES_RUNNER: kubernetes

  job:
    tags:
      - docker
      - $KUBERNETES_RUNNER
    script:
      - echo "Hello runner selector feature"
```
