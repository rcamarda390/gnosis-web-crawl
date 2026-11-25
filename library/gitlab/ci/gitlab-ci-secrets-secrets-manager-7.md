---
title: "GitLab Secrets Manager: Error: secret source group is not accessible from this project"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/secrets/secrets_manager
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab Secrets Manager: Error: secret source group is not accessible from this project."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-secrets-secrets-manager.md
  - by-subject/gitlab/ci/gitlab-ci-secrets-secrets-manager-6.md
---

# GitLab Secrets Manager

> Source: https://docs.gitlab.com/ci/secrets/secrets_manager · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab Secrets Manager: Error: secret source group is not accessible from this project.

## Error: secret source group is not accessible from this project

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/work_items/633509) in GitLab 19.6.

A job fails with this error before it runs when a secret uses
source: group/<full-path-to-group> and that group is not the project's group or one of its parent groups.
For example, this happens in a pipeline for a merge request from a fork, because the pipeline runs in the fork project.

GitLab still creates the pipeline. Only the jobs that use the secret fail.
Other jobs in the pipeline run as usual.

To resolve this error, do one of the following:

- Change source to the project's group or one of its parent groups.
- Use [rules](by-subject/gitlab/ci/gitlab-ci-yaml.md) to run the job only in projects that can read the secret.
  For example, if source is the top-level group group/my-group, use
  if: $CI_PROJECT_ROOT_NAMESPACE == "my-group".
