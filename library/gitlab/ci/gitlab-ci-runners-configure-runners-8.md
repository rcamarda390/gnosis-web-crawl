---
title: "Configuring runners: Git fetch extra flags"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/runners/configure_runners
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Configuring runners: Git fetch extra flags."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-runners-configure-runners.md
  - by-subject/gitlab/ci/gitlab-ci-runners-configure-runners-7.md
  - by-subject/gitlab/ci/gitlab-ci-runners-configure-runners-9.md
---

# Configuring runners

> Source: https://docs.gitlab.com/ci/runners/configure_runners · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Configuring runners: Git fetch extra flags.

## Git fetch extra flags

Use the GIT_FETCH_EXTRA_FLAGS variable to control the behavior of
git fetch. You can set it globally or per-job in the [variables](by-subject/gitlab/ci/gitlab-ci-yaml.md) section.

GIT_FETCH_EXTRA_FLAGS accepts all options of the [git fetch](by-subject/git/general/git-git-fetch.md) command. However, GIT_FETCH_EXTRA_FLAGS flags are appended after the default flags that can't be modified.

The default flags are:

- GIT_DEPTH.
- The list of [refspecs](https://git-scm.com/book/en/v2/Git-Internals-The-Refspec).
- A remote called origin.

If GIT_FETCH_EXTRA_FLAGS is:

- Not specified, git fetch flags default to --prune --quiet along with the default flags.
- Given the value none, git fetch is executed only with the default flags.

For example, the default flags are --prune --quiet, so you can make git fetch more verbose by overriding this with just --prune:

```yaml
variables:
  GIT_FETCH_EXTRA_FLAGS: --prune
script:
  - ls -al cache/
```

The previous configuration results in git fetch being called this way:

```shell
git fetch origin $REFSPECS --depth 20  --prune
```

Where $REFSPECS is a value provided to the runner internally by GitLab.

## Git clone extra flags

Use the GIT_CLONE_EXTRA_FLAGS variable to pass extra arguments to the native git clone operation.
You can set it globally or per-job in the [variables](by-subject/gitlab/ci/gitlab-ci-yaml.md) section.

To use GIT_CLONE_EXTRA_FLAGS:

- Set FF_USE_GIT_NATIVE_CLONE to true to enable the native git clone functionality.
- Set GIT_STRATEGY to clone to use the clone strategy instead of fetch.
- The Git client must be at least version 2.49. This condition is met automatically if the
  [helper image](https://docs.gitlab.com/runner/configuration/advanced-configuration/#helper-image)
  is a Linux-flavored image, version 18.1 or later.

GIT_CLONE_EXTRA_FLAGS accepts all options of the git clone command. The flags are appended to the native
git clone command to provide flexibility for advanced use cases, including referencing alternate repositories
or optimizing clone performance.

For example, you can optimize clone performance by using a reference repository:

```yaml
variables:
  FF_USE_GIT_NATIVE_CLONE: true
  GIT_STRATEGY: clone
  GIT_CLONE_EXTRA_FLAGS: "--reference-if-available /tmp/test"
```

If GIT_CLONE_EXTRA_FLAGS is not specified, git clone uses only the default flags.

## Git LFS pull flags

- [Introduced](https://gitlab.com/gitlab-org/gitlab-runner/-/merge_requests/7417) in GitLab Runner 19.6.

Use the GIT_LFS_PULL_FLAGS variable to control the behavior of git lfs pull.
You can set it globally or for each job in the [variables](by-subject/gitlab/ci/gitlab-ci-yaml.md) section.

GIT_LFS_PULL_FLAGS accepts all options of the
[git lfs pull](https://github.com/git-lfs/git-lfs/blob/main/docs/man/git-lfs-pull.adoc) command.
The flags are appended to the git lfs pull command that the runner runs for the repository after
checkout, and for each submodule when GIT_SUBMODULE_STRATEGY is set to
normal or recursive. In a submodule, patterns are relative to the root of that submodule, not the
root of the parent repository. An --include pattern for paths in the parent repository can exclude
all Git LFS objects in a submodule.

Use this variable to fetch only the Git LFS objects that a job needs. Jobs that skip large
objects need less disk space on the runner and check out faster.

If GIT_LFS_PULL_FLAGS is:

- Not specified, the runner runs git lfs pull without additional flags.
- Given the value none, the runner runs git lfs pull without additional flags. Use none in a
  job to clear a value that is set globally.

Files that the flags exclude stay in the working directory as Git LFS pointer files. A job that
reads one of these files gets a small text file, not the file contents.

For example, to fetch only the Git LFS objects under assets/ and skip everything under videos/:

```yaml
build:
  variables:
    GIT_LFS_PULL_FLAGS: --include=assets/** --exclude=videos/**
  script:
    - ls -al assets/
```

The previous configuration results in the runner calling git lfs pull this way:

```shell
git lfs pull --include='assets/**' --exclude='videos/**'
```
