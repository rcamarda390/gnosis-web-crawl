---
title: "Configuring runners: Git strategy (cont. 1)"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/runners/configure_runners
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Configuring runners: Git strategy (cont. 1)."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-runners-configure-runners.md
  - by-subject/gitlab/ci/gitlab-ci-runners-configure-runners-6.md
  - by-subject/gitlab/ci/gitlab-ci-runners-configure-runners-8.md
---

# Configuring runners

> Source: https://docs.gitlab.com/ci/runners/configure_runners · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Configuring runners: Git strategy (cont. 1).

## Git strategy (cont. 1)

Unlike none, the empty Git strategy deletes and then re-creates
a dedicated build directory before downloading cache or artifact files.
Like none, this strategy skips the GitLab Runner pre_get_sources_script and
post_get_sources_script hooks and the job-level
hooks:pre_get_sources_script, because no Git sources are fetched.
Use the empty Git strategy when:

- You do not need the repository data to be present.
- You want a clean, controlled, or customized starting state every time a job runs.

## Git submodule strategy

The GIT_SUBMODULE_STRATEGY variable is used to control if / how
[Git submodules](https://git-scm.com/book/en/v2/Git-Tools-Submodules) are included when fetching the code before a build. You can set them
globally or per-job in the [variables](by-subject/gitlab/ci/gitlab-ci-yaml.md) section.

The three possible values are none, normal, and recursive:

- none means that submodules are not included when fetching the project
  code. This setting matches the default behavior in versions before 1.10.

- normal means that only the top-level submodules are included. It's
  equivalent to:

  ```shell
  git submodule sync
  git submodule update --init
  ```

- recursive means that all submodules (including submodules of submodules)
  are included. This feature needs Git v1.8.1 and later. When using a
  GitLab Runner with an executor not based on Docker, make sure the Git version
  meets that requirement. It's equivalent to:

  ```shell
  git submodule sync --recursive
  git submodule update --init --recursive
  ```

For this feature to work correctly, the submodules must be configured
(in .gitmodules) with either:

- the HTTP(S) URL of a publicly-accessible repository, or
- a relative path to another repository on the same GitLab server. See the
  [Git submodules](https://docs.gitlab.com/ci/runners/git_submodules.md) documentation.

You can provide additional flags to control advanced behavior using GIT_SUBMODULE_UPDATE_FLAGS.

## Git checkout

The GIT_CHECKOUT variable can be used when the GIT_STRATEGY is set to either
clone or fetch to specify whether a git checkout should be run. If not
specified, it defaults to true. You can set them globally or per-job in the
[variables](by-subject/gitlab/ci/gitlab-ci-yaml.md) section.

If set to false, the runner:

- when doing fetch - updates the repository and leaves the working copy on
  the current revision,
- when doing clone - clones the repository and leaves the working copy on the
  default branch.

If GIT_CHECKOUT is set to true, both clone and fetch work the same way.
The runner checks out the working copy of a revision related
to the CI pipeline:

```yaml
variables:
  GIT_STRATEGY: clone
  GIT_CHECKOUT: "false"
script:
  - git checkout -B master origin/master
  - git merge $CI_COMMIT_SHA
```

## Git clean flags

The GIT_CLEAN_FLAGS variable is used to control the default behavior of
git clean after checking out the sources. You can set it globally or per-job in the
[variables](by-subject/gitlab/ci/gitlab-ci-yaml.md) section.

GIT_CLEAN_FLAGS accepts all possible options of the [git clean](https://git-scm.com/docs/git-clean)
command.

git clean is disabled if GIT_CHECKOUT: "false" is specified.

If GIT_CLEAN_FLAGS is:

- Not specified, git clean flags default to -ffdx.
- Given the value none, git clean is not executed.

For example:

```yaml
variables:
  GIT_CLEAN_FLAGS: -ffdx -e cache/
script:
  - ls -al cache/
```
