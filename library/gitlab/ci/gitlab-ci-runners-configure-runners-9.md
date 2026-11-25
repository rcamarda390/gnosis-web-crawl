---
title: "Configuring runners: Git LFS pull flags (cont. 1)"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/runners/configure_runners
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Configuring runners: Git LFS pull flags (cont. 1)."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-runners-configure-runners.md
  - by-subject/gitlab/ci/gitlab-ci-runners-configure-runners-8.md
  - by-subject/gitlab/ci/gitlab-ci-runners-configure-runners-10.md
---

# Configuring runners

> Source: https://docs.gitlab.com/ci/runners/configure_runners · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Configuring runners: Git LFS pull flags (cont. 1).

## Git LFS pull flags (cont. 1)

The runner splits the value of GIT_LFS_PULL_FLAGS on whitespace, so patterns that contain
spaces are not supported. To give more than one pattern, separate them with commas, for example,
--include=assets/,docs/. Do not put quotes around patterns in GIT_LFS_PULL_FLAGS. The quotes
become part of the pattern, and the pattern does not match any files.

This variable has no effect when:

- GIT_LFS_SKIP_SMUDGE is set to true, because the runner skips
  git lfs pull.
- GIT_CHECKOUT is set to false, because the runner does not check out the
  repository or its submodules.
- GIT_STRATEGY is set to none or empty.

## Sync or exclude specific submodules from CI jobs

Use the GIT_SUBMODULE_PATHS variable to control which submodules have to be synced or updated.
You can set it globally or per-job in the [variables](by-subject/gitlab/ci/gitlab-ci-yaml.md) section.

The path syntax is the same as [git submodule](https://git-scm.com/docs/git-submodule#Documentation/git-submodule.txt-ltpathgt82308203):

- To sync and update specific paths:

  ```yaml
  variables:
     GIT_SUBMODULE_PATHS: submoduleA submoduleB
  ```

- To exclude specific paths:

  ```yaml
  variables:
     GIT_SUBMODULE_PATHS: ":(exclude)submoduleA :(exclude)submoduleB"
  ```

> [!warning]
> Git ignores nested paths. To ignore a nested submodule, exclude
> the parent submodule and then manually clone it in the job's scripts. For example,
> git clone <repo> --recurse-submodules=':(exclude)nested-submodule'. Make sure
> to wrap the string in single quotes so the YAML can be parsed successfully.

## Git submodule update flags

Use the GIT_SUBMODULE_UPDATE_FLAGS variable to control the behavior of git submodule update
when GIT_SUBMODULE_STRATEGY is set to either normal or recursive.
You can set it globally or per-job in the [variables](by-subject/gitlab/ci/gitlab-ci-yaml.md) section.

GIT_SUBMODULE_UPDATE_FLAGS accepts all options of the
[git submodule update](https://git-scm.com/docs/git-submodule#Documentation/git-submodule.txt-update--init--remote-N--no-fetch--no-recommend-shallow-f--force--checkout--rebase--merge--referenceltrepositorygt--depthltdepthgt--recursive--jobsltngt--no-single-branch--ltpathgt82308203)
subcommand. However, GIT_SUBMODULE_UPDATE_FLAGS flags are appended after a few default flags:

- --init, if GIT_SUBMODULE_STRATEGY was set to normal or recursive.
- --recursive, if GIT_SUBMODULE_STRATEGY was set to recursive.
- GIT_DEPTH. See the default value in the shallow cloning section.

Git honors the last occurrence of a flag in the list of arguments, so manually
providing them in GIT_SUBMODULE_UPDATE_FLAGS overrides these default flags.

For example, you can use this variable to:

- Fetch the latest remote HEAD instead of the tracked commit in the
  repository (default) to automatically update all submodules with the
  --remote flag.
- Speed up the checkout by fetching submodules in multiple parallel jobs with
  the --jobs 4 flag.

```yaml
variables:
  GIT_SUBMODULE_STRATEGY: recursive
  GIT_SUBMODULE_UPDATE_FLAGS: --remote --jobs 4
script:
  - ls -al .git/modules/
```

The previous configuration results in git submodule update being called this way:

```shell
git submodule update --init --depth 20 --recursive --remote --jobs 4
```
