---
title: "CI/CD for external repositories: Known issues"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/ci_cd_for_external_repos
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use CI/CD for external repositories: Known issues."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-ci-cd-for-external-repos.md
---

# CI/CD for external repositories

> Source: https://docs.gitlab.com/ci/ci_cd_for_external_repos · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CI/CD for external repositories: Known issues.

## Known issues

This feature does not support:

- The [manual connection method](https://docs.gitlab.com/ci/github_integration.md#connect-manually) required for GitHub Enterprise.
  If the integration is connected manually, external pull requests [do not trigger pipelines](https://gitlab.com/gitlab-org/gitlab/-/issues/323336#note_884820753).
- Pull requests from fork repositories. [Pull Requests from fork repositories are ignored](https://gitlab.com/gitlab-org/gitlab/-/issues/5667).

Given that GitLab creates two pipelines, if changes are pushed to a remote branch that
references an open Pull Request, both contribute to the status of the Pull Request
through GitHub integration. If you want to exclusively run pipelines on external pull
requests and not on branches you can add except: [branches] to the job specs.
[Read more](https://gitlab.com/gitlab-org/gitlab/-/issues/24089#workaround).

## Troubleshooting

- [Pull mirroring is not triggering pipelines](https://docs.gitlab.com/user/project/repository/mirror/troubleshooting.md#pull-mirroring-is-not-triggering-pipelines).
- [Fix hard failures when mirroring](https://docs.gitlab.com/user/project/repository/mirror/pull.md#fix-hard-failures-when-mirroring).
