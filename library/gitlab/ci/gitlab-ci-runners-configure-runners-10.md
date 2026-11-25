---
title: "Configuring runners: Git submodule update flags (cont. 1)"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/runners/configure_runners
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Configuring runners: Git submodule update flags (cont. 1)."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-runners-configure-runners.md
  - by-subject/gitlab/ci/gitlab-ci-runners-configure-runners-9.md
  - by-subject/gitlab/ci/gitlab-ci-runners-configure-runners-11.md
---

# Configuring runners

> Source: https://docs.gitlab.com/ci/runners/configure_runners · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Configuring runners: Git submodule update flags (cont. 1).

## Git submodule update flags (cont. 1)

> [!warning]
> You should be aware of the implications for the security, stability, and
> reproducibility of your builds when using the --remote flag. In most cases,
> it is better to explicitly track submodule commits as designed, and update them
> using an auto-remediation/dependency bot.
>
> The --remote flag is not required to check out submodules at their committed
> revisions. Use this flag only when you want to automatically update submodules
> to their latest remote versions.

The behavior of --remote depends on your Git version.
If the branch specified in your superproject's .gitmodules file is different from the
default branch of the submodule repository, some Git versions fail with this error:

fatal: Unable to find refs/remotes/origin/<branch> revision in submodule path '<submodule-path>'

The runner implements a "best effort" fallback that attempts to
pull remote refs when the submodule update fails.

If this fallback does not work with your Git version, try one of the following
workarounds:

- Update the submodule repository's default branch to match the branch set in
  .gitmodules in the superproject.
- Set GIT_SUBMODULE_DEPTH to 0.
- Update the submodules separately and remove the --remote flag from
  GIT_SUBMODULE_UPDATE_FLAGS.

## Rewrite submodule URLs to HTTPS

Use the GIT_SUBMODULE_FORCE_HTTPS variable to force a rewrite of all Git and SSH submodule URLs to HTTPS.
You can clone submodules that use absolute URLs on the same GitLab instance, even if they were
configured with a Git or SSH protocol.

```yaml
variables:
  GIT_SUBMODULE_STRATEGY: recursive
  GIT_SUBMODULE_FORCE_HTTPS: "true"
```

When enabled, GitLab Runner uses a [CI/CD job token](https://docs.gitlab.com/ci/jobs/ci_job_token.md) to clone the submodules.
The token uses the permissions of the user executing the job and does not require SSH credentials.

## Skip Git LFS objects

Use the GIT_LFS_SKIP_SMUDGE variable to skip downloading [Git LFS](https://docs.gitlab.com/topics/git/lfs/_index.md)
objects when the runner checks out the repository. When set to true, the runner does not
run git lfs pull, and files tracked by Git LFS are checked out as pointer files instead of
their content.

```yaml
variables:
  GIT_LFS_SKIP_SMUDGE: "true"
```

Any tool in the job that reads files tracked by Git LFS reads the pointer files, not the file content.
For example, a security scanner does not analyze the content of those files, and the job still succeeds.
