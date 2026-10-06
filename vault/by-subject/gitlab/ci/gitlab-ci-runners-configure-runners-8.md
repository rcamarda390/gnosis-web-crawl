---
title: "Configuring runners: Git checkout"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/runners/configure_runners
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Configuring runners: Git checkout."
relates_to: ["gitlab-ci-runners-configure-runners", "gitlab-ci-runners-configure-runners-7", "gitlab-ci-runners-configure-runners-9"]
---

# Configuring runners

> Source: https://docs.gitlab.com/ci/runners/configure_runners · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Configuring runners: Git checkout.

## Git checkout

The `GIT_CHECKOUT` variable can be used when the `GIT_STRATEGY` is set to either
`clone` or `fetch` to specify whether a `git checkout` should be run. If not
specified, it defaults to true. You can set them globally or per-job in the
[`variables`](../yaml/_index.md#variables) section.

If set to `false`, the runner:

- when doing `fetch` - updates the repository and leaves the working copy on
  the current revision,
- when doing `clone` - clones the repository and leaves the working copy on the
  default branch.

If `GIT_CHECKOUT` is set to `true`, both `clone` and `fetch` work the same way.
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

The `GIT_CLEAN_FLAGS` variable is used to control the default behavior of
`git clean` after checking out the sources. You can set it globally or per-job in the
[`variables`](../yaml/_index.md#variables) section.

`GIT_CLEAN_FLAGS` accepts all possible options of the [`git clean`](https://git-scm.com/docs/git-clean)
command.

`git clean` is disabled if `GIT_CHECKOUT: "false"` is specified.

If `GIT_CLEAN_FLAGS` is:

- Not specified, `git clean` flags default to `-ffdx`.
- Given the value `none`, `git clean` is not executed.

For example:

```yaml
variables:
  GIT_CLEAN_FLAGS: -ffdx -e cache/
script:
  - ls -al cache/
```

## Git fetch extra flags

Use the `GIT_FETCH_EXTRA_FLAGS` variable to control the behavior of
`git fetch`. You can set it globally or per-job in the [`variables`](../yaml/_index.md#variables) section.

`GIT_FETCH_EXTRA_FLAGS` accepts all options of the [`git fetch`](https://git-scm.com/docs/git-fetch) command. However, `GIT_FETCH_EXTRA_FLAGS` flags are appended after the default flags that can't be modified.

The default flags are:

- [`GIT_DEPTH`](#shallow-cloning).
- The list of [refspecs](https://git-scm.com/book/en/v2/Git-Internals-The-Refspec).
- A remote called `origin`.

If `GIT_FETCH_EXTRA_FLAGS` is:

- Not specified, `git fetch` flags default to `--prune --quiet` along with the default flags.
- Given the value `none`, `git fetch` is executed only with the default flags.

For example, the default flags are `--prune --quiet`, so you can make `git fetch` more verbose by overriding this with just `--prune`:

```yaml
variables:
  GIT_FETCH_EXTRA_FLAGS: --prune
script:
  - ls -al cache/
```

The previous configuration results in `git fetch` being called this way:

```shell
git fetch origin $REFSPECS --depth 20  --prune
```

Where `$REFSPECS` is a value provided to the runner internally by GitLab.

## Git clone extra flags

Use the `GIT_CLONE_EXTRA_FLAGS` variable to pass extra arguments to the native `git clone` operation.
You can set it globally or per-job in the [`variables`](../yaml/_index.md#variables) section.

To use `GIT_CLONE_EXTRA_FLAGS`:

- Set `FF_USE_GIT_NATIVE_CLONE` to `true` to enable the native `git clone` functionality.
- Set `GIT_STRATEGY` to `clone` to use the clone strategy instead of fetch.
- The Git client must be at least version 2.49. This condition is met automatically if the
  [helper image](https://docs.gitlab.com/runner/configuration/advanced-configuration/#helper-image)
  is a Linux-flavored image, version 18.1 or later.

`GIT_CLONE_EXTRA_FLAGS` accepts all options of the `git clone` command. The flags are appended to the native
`git clone` command to provide flexibility for advanced use cases, including referencing alternate repositories
or optimizing clone performance.

For example, you can optimize clone performance by using a reference repository:

```yaml
variables:
  FF_USE_GIT_NATIVE_CLONE: true
  GIT_STRATEGY: clone
  GIT_CLONE_EXTRA_FLAGS: "--reference-if-available /tmp/test"
```

If `GIT_CLONE_EXTRA_FLAGS` is not specified, `git clone` uses only the default flags.
