---
title: "Configuring runners: Sync or exclude specific submodules from CI jobs"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/runners/configure_runners
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Configuring runners: Sync or exclude specific submodules from CI jobs."
relates_to: ["gitlab-ci-runners-configure-runners", "gitlab-ci-runners-configure-runners-8", "gitlab-ci-runners-configure-runners-10"]
---

# Configuring runners

> Source: https://docs.gitlab.com/ci/runners/configure_runners · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Configuring runners: Sync or exclude specific submodules from CI jobs.

## Sync or exclude specific submodules from CI jobs

Use the `GIT_SUBMODULE_PATHS` variable to control which submodules have to be synced or updated.
You can set it globally or per-job in the [`variables`](../yaml/_index.md#variables) section.

The path syntax is the same as [`git submodule`](https://git-scm.com/docs/git-submodule#Documentation/git-submodule.txt-ltpathgt82308203):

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
> `git clone <repo> --recurse-submodules=':(exclude)nested-submodule'`. Make sure
> to wrap the string in single quotes so the YAML can be parsed successfully.

## Git submodule update flags

Use the `GIT_SUBMODULE_UPDATE_FLAGS` variable to control the behavior of `git submodule update`
when [`GIT_SUBMODULE_STRATEGY`](#git-submodule-strategy) is set to either `normal` or `recursive`.
You can set it globally or per-job in the [`variables`](../yaml/_index.md#variables) section.

`GIT_SUBMODULE_UPDATE_FLAGS` accepts all options of the
[`git submodule update`](https://git-scm.com/docs/git-submodule#Documentation/git-submodule.txt-update--init--remote-N--no-fetch--no-recommend-shallow-f--force--checkout--rebase--merge--referenceltrepositorygt--depthltdepthgt--recursive--jobsltngt--no-single-branch--ltpathgt82308203)
subcommand. However, `GIT_SUBMODULE_UPDATE_FLAGS` flags are appended after a few default flags:

- `--init`, if [`GIT_SUBMODULE_STRATEGY`](#git-submodule-strategy) was set to `normal` or `recursive`.
- `--recursive`, if [`GIT_SUBMODULE_STRATEGY`](#git-submodule-strategy) was set to `recursive`.
- `GIT_DEPTH`. See the default value in the [shallow cloning](#shallow-cloning) section.

Git honors the last occurrence of a flag in the list of arguments, so manually
providing them in `GIT_SUBMODULE_UPDATE_FLAGS` overrides these default flags.

For example, you can use this variable to:

- Fetch the latest remote `HEAD` instead of the tracked commit in the
  repository (default) to automatically update all submodules with the
  `--remote` flag.
- Speed up the checkout by fetching submodules in multiple parallel jobs with
  the `--jobs 4` flag.

```yaml
variables:
  GIT_SUBMODULE_STRATEGY: recursive
  GIT_SUBMODULE_UPDATE_FLAGS: --remote --jobs 4
script:
  - ls -al .git/modules/
```

The previous configuration results in `git submodule update` being called this way:

```shell
git submodule update --init --depth 20 --recursive --remote --jobs 4
```

## Git submodule update flags (cont. 1)

> [!warning]
> You should be aware of the implications for the security, stability, and
> reproducibility of your builds when using the `--remote` flag. In most cases,
> it is better to explicitly track submodule commits as designed, and update them
> using an auto-remediation/dependency bot.
>
> The `--remote` flag is not required to check out submodules at their committed
> revisions. Use this flag only when you want to automatically update submodules
> to their latest remote versions.

The behavior of `--remote` depends on your Git version.
If the branch specified in your superproject's `.gitmodules` file is different from the
default branch of the submodule repository, some Git versions fail with this error:

`fatal: Unable to find refs/remotes/origin/<branch> revision in submodule path '<submodule-path>'`

The runner implements a "best effort" fallback that attempts to
pull remote refs when the submodule update fails.

If this fallback does not work with your Git version, try one of the following
workarounds:

- Update the submodule repository's default branch to match the branch set in
  `.gitmodules` in the superproject.
- Set `GIT_SUBMODULE_DEPTH` to `0`.
- Update the submodules separately and remove the `--remote` flag from
  `GIT_SUBMODULE_UPDATE_FLAGS`.
