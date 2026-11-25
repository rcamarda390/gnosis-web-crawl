---
title: "Configuring runners: Configure runner behavior with variables"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/runners/configure_runners
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Configuring runners: Configure runner behavior with variables."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-runners-configure-runners.md
  - by-subject/gitlab/ci/gitlab-ci-runners-configure-runners-5.md
  - by-subject/gitlab/ci/gitlab-ci-runners-configure-runners-7.md
---

# Configuring runners

> Source: https://docs.gitlab.com/ci/runners/configure_runners · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Configuring runners: Configure runner behavior with variables.

## Configure runner behavior with variables

You can use [CI/CD variables](by-subject/gitlab/ci/gitlab-ci-variables.md) to configure runner Git behavior
globally or for individual jobs:

- GIT_STRATEGY
- GIT_SUBMODULE_STRATEGY
- GIT_CHECKOUT
- GIT_CLEAN_FLAGS
- GIT_FETCH_EXTRA_FLAGS
- GIT_CLONE_EXTRA_FLAGS
- GIT_LFS_PULL_FLAGS
- GIT_SUBMODULE_UPDATE_FLAGS
- GIT_SUBMODULE_FORCE_HTTPS
- GIT_LFS_SKIP_SMUDGE
- GIT_DEPTH (shallow cloning)
- GIT_SUBMODULE_DEPTH
- GIT_CLONE_PATH (custom build directories)
- TRANSFER_METER_FREQUENCY (artifact/cache meter update frequency)
- ARTIFACT_COMPRESSION_LEVEL (artifact archiver compression level)
- ARTIFACT_DIRECT_DOWNLOAD (artifact downloads from object storage)
- CACHE_COMPRESSION_LEVEL (cache archiver compression level)
- CACHE_REQUEST_TIMEOUT (cache request timeout)
- RUNNER_SCRIPT_TIMEOUT
- RUNNER_AFTER_SCRIPT_TIMEOUT
- AFTER_SCRIPT_IGNORE_ERRORS

You can also use variables to configure how many times a runner
attempts certain stages of job execution.

When using the Kubernetes executor, you can use variables to
[override Kubernetes CPU and memory allocations for requests and limits](https://docs.gitlab.com/runner/executors/kubernetes/#overwrite-container-resources).

## Configure runner behavior with variables (cont. 1)

[Runner feature flags](https://docs.gitlab.com/runner/configuration/feature-flags/#available-feature-flags) are also accepted as
[job and pipeline variables](https://docs.gitlab.com/runner/configuration/feature-flags/#enable-feature-flag-in-pipeline-configuration).

## Git strategy

The GIT_STRATEGY variable configures how the build directory is prepared and
repository content is fetched. You can set this variable globally or per job
in the [variables](by-subject/gitlab/ci/gitlab-ci-yaml.md) section.

```yaml
variables:
  GIT_STRATEGY: clone
```

Possible values are clone, fetch, none, and empty. If you do not specify a value,
jobs use the [project's pipeline setting](https://docs.gitlab.com/ci/pipelines/settings.md#choose-the-default-git-strategy).

clone is the slowest option. It clones the repository from scratch for every
job, ensuring that the local working copy is always pristine.
If an existing worktree is found, it is removed before cloning.

fetch is faster as it re-uses the local working copy (falling back to clone
if it does not exist). git clean is used to undo any changes made by the last
job, and git fetch is used to retrieve commits made after the last job ran.

However, fetch does require access to the previous worktree. This works
well when using the shell or docker executor because these
try to preserve worktrees and try to re-use them by default.

This has limitations when using the [Docker Machine executor](https://docs.gitlab.com/runner/executors/docker_machine/).

A Git strategy of none also re-uses the local working copy, but skips all Git
operations usually done by GitLab. GitLab Runner pre_get_sources_script and
post_get_sources_script hooks and the job-level
[hooks:pre_get_sources_script](by-subject/gitlab/ci/gitlab-ci-yaml.md)
are also skipped, if present. This strategy could mean you need to add fetch and
checkout commands to [your .gitlab-ci.yml script](by-subject/gitlab/ci/gitlab-ci-yaml.md).

It can be used for jobs that operate exclusively on artifacts, like a deployment job.
Git repository data may be present, but it's likely out of date. You should only
rely on files brought into the local working copy from cache or artifacts. Be
aware that cache and artifact files from previous pipelines might still be present.
