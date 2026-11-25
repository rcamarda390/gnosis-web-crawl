---
title: "Configuring runners: Custom build directories"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/runners/configure_runners
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Configuring runners: Custom build directories."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-runners-configure-runners.md
  - by-subject/gitlab/ci/gitlab-ci-runners-configure-runners-11.md
  - by-subject/gitlab/ci/gitlab-ci-runners-configure-runners-13.md
---

# Configuring runners

> Source: https://docs.gitlab.com/ci/runners/configure_runners · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Configuring runners: Custom build directories.

## Custom build directories

By default, GitLab Runner clones the repository in a unique subpath of the
$CI_BUILDS_DIR directory. However, your project might require the code in a
specific directory (Go projects, for example). In that case, you can specify
the GIT_CLONE_PATH variable to tell the runner the directory to clone the
repository in:

```yaml
variables:
  GIT_CLONE_PATH: $CI_BUILDS_DIR/project-name

test:
  script:
    - pwd
```

The GIT_CLONE_PATH must always be inside $CI_BUILDS_DIR. The directory set in $CI_BUILDS_DIR
is dependent on executor and configuration of [runners.builds_dir](https://docs.gitlab.com/runner/configuration/advanced-configuration/#the-runners-section)
setting.

This can only be used when custom_build_dir is enabled in the
[runner's configuration](https://docs.gitlab.com/runner/configuration/advanced-configuration/#the-runnerscustom_build_dir-section).

#### Handling concurrency

An executor that uses a concurrency greater than 1 might lead
to failures. Multiple jobs might be working on the same directory if the builds_dir
is shared between jobs.

The runner does not try to prevent this situation. It's up to the administrator
and developers to comply with the requirements of runner configuration.

To avoid this scenario, you can use a unique path in $CI_BUILDS_DIR, because runner
exposes two additional variables that provide a unique ID of concurrency:

- $CI_CONCURRENT_ID: Unique ID for all jobs running in the given executor.
- $CI_CONCURRENT_PROJECT_ID: Unique ID for all jobs running in the given executor and project.

The most stable configuration that should work well in any scenario and on any executor
is to use $CI_CONCURRENT_ID in the GIT_CLONE_PATH. For example:

```yaml
variables:
  GIT_CLONE_PATH: $CI_BUILDS_DIR/$CI_CONCURRENT_ID/project-name

test:
  script:
    - pwd -P
```

## Custom build directories (cont. 1)

The $CI_CONCURRENT_PROJECT_ID should be used in conjunction with $CI_PROJECT_PATH.
$CI_PROJECT_PATH provides a path of a repository in the group/subgroup/project format.
For example:

```yaml
variables:
  GIT_CLONE_PATH: $CI_BUILDS_DIR/$CI_CONCURRENT_ID/$CI_PROJECT_PATH

test:
  script:
    - pwd -P
```

#### Nested paths

The value of GIT_CLONE_PATH expands once. You cannot nest variables
in this value.

For example, you define the following variables in your
.gitlab-ci.yml file:

```yaml
variables:
  GOPATH: $CI_BUILDS_DIR/go
  GIT_CLONE_PATH: $GOPATH/src/namespace/project
```

The value of GIT_CLONE_PATH is expanded once into
$CI_BUILDS_DIR/go/src/namespace/project, and results in failure
because $CI_BUILDS_DIR is not expanded.

## Ignore errors in after_script

You can use [after_script](by-subject/gitlab/ci/gitlab-ci-yaml.md) in a job to define an array of commands
that should run after the job's before_script and script sections. The after_script commands
run regardless of the script termination status (failure or success).

By default, GitLab Runner ignores any errors that happen when after_script runs.
To set the job to fail immediately on errors when after_script runs, set the
AFTER_SCRIPT_IGNORE_ERRORS CI/CD variable to false. For example:

```yaml
variables:
  AFTER_SCRIPT_IGNORE_ERRORS: false
```

## Job stages attempts

You can set the number of attempts that the running job tries to execute
the following stages:

| Variable                        | Description |
|---------------------------------|-------------|
| ARTIFACT_DOWNLOAD_ATTEMPTS    | Number of attempts to download artifacts running a job |
| EXECUTOR_JOB_SECTION_ATTEMPTS | The number of attempts to run a section in a job after a [No Such Container](https://gitlab.com/gitlab-org/gitlab-runner/-/issues/4450) error ([Docker executor](https://docs.gitlab.com/runner/executors/docker/) only). |
| GET_SOURCES_ATTEMPTS          | Number of attempts to fetch sources running a job |
| RESTORE_CACHE_ATTEMPTS        | Number of attempts to restore the cache running a job |

The default is one single attempt.

Example:

```yaml
variables:
  GET_SOURCES_ATTEMPTS: 3
```

You can set them globally or per-job in the [variables](by-subject/gitlab/ci/gitlab-ci-yaml.md) section.
