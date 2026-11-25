---
title: "CI/CD for external repositories"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/ci_cd_for_external_repos
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use CI/CD for external repositories."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-ci-cd-for-external-repos-2.md
---

# CI/CD for external repositories

> Source: https://docs.gitlab.com/ci/ci_cd_for_external_repos · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CI/CD for external repositories.

- Tier: Premium, Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

GitLab CI/CD can be used with [GitHub](https://docs.gitlab.com/ci/github_integration.md), [Bitbucket Cloud](https://docs.gitlab.com/ci/bitbucket_integration.md),
or any other Git server. Some known issues exist.

Instead of moving your entire project to GitLab, you can connect your
external repository to get the benefits of GitLab CI/CD.

Connecting an external repository sets up [repository mirroring](https://docs.gitlab.com/user/project/repository/mirror/_index.md)
and creates a lightweight project with issues, merge requests, wiki, and
snippets disabled. These features
[can be re-enabled later](by-subject/gitlab/user/gitlab-user-project-settings.md).

## Connect to an external repository

To connect to an external repository:

1. In the upper-right corner, select and.
1. Select.
1. Select GitHub or.
1. Complete the fields.

If the option is not available:

- The GitLab instance might not have any import sources configured.
  Ask an administrator to check the [import sources configuration](https://docs.gitlab.com/administration/settings/import_and_export_settings.md#configure-allowed-import-sources).
- [Project mirroring](https://docs.gitlab.com/user/project/repository/mirror/_index.md) might be disabled.
  If disabled, only administrators can use the option.
  Ask an administrator to check the [project mirroring configuration](https://docs.gitlab.com/administration/settings/visibility_and_access_controls.md#enable-project-mirroring).

## Pipelines for external pull requests

When using GitLab CI/CD with an [external repository on GitHub](https://docs.gitlab.com/ci/github_integration.md),
it's possible to run a pipeline in the context of a Pull Request.

When you push changes to a remote branch in GitHub, GitLab CI/CD can run a pipeline for
the branch. However, when you open or update a Pull Request for that branch you may want to:

- Run extra jobs.
- Not run specific jobs.

For example:

```yaml
always-run:
  script: echo 'this should always run'

on-pull-requests:
  script: echo 'this should run on pull requests'
  rules:
    - if: $CI_PIPELINE_SOURCE == "external_pull_request_event"

except-pull-requests:
  script: echo 'This should not run for pull requests, but runs in other cases.'
  rules:
    - if: $CI_PIPELINE_SOURCE == "external_pull_request_event"
      when: never
    - when: on_success
```

## Pipeline execution for external pull requests

When a repository is imported from GitHub, GitLab subscribes to webhooks
for push and pull_request events. After a pull_request event is received,
the Pull Request data is stored and kept as a reference. If the Pull Request
has just been created, GitLab immediately creates a pipeline for the external
pull request.

If changes are pushed to the branch referenced by the Pull Request and the
Pull Request is still open, a pipeline for the external pull request is
created.

GitLab CI/CD creates 2 pipelines in this case. One for the
branch push and one for the external pull request.

After the Pull Request is closed, no pipelines are created for the external pull
request, even if new changes are pushed to the same branch.

## Additional predefined variables

By using pipelines for external pull requests, GitLab exposes additional
[predefined variables](https://docs.gitlab.com/variables/predefined_variables.md) to the pipeline jobs.

The variable names are prefixed with CI_EXTERNAL_PULL_REQUEST_.
