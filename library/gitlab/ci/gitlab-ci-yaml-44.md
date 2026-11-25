---
title: "CI/CD YAML syntax reference: parallel (cont. 2)"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/yaml
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use CI/CD YAML syntax reference: parallel (cont. 2)."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-yaml.md
  - by-subject/gitlab/ci/gitlab-ci-yaml-43.md
  - by-subject/gitlab/ci/gitlab-ci-yaml-45.md
---

# CI/CD YAML syntax reference

> Source: https://docs.gitlab.com/ci/yaml · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CI/CD YAML syntax reference: parallel (cont. 2).

## parallel (cont. 2)

- [Run a one-dimensional matrix of parallel jobs](https://docs.gitlab.com/jobs/job_control.md#run-a-one-dimensional-matrix-of-parallel-jobs).
- [Run a matrix of triggered parallel jobs](https://docs.gitlab.com/jobs/job_control.md#run-a-matrix-of-parallel-trigger-jobs).
- [Select different runner tags for each parallel matrix job](https://docs.gitlab.com/jobs/job_control.md#select-different-runner-tags-for-each-parallel-matrix-job).
- [Use matrix variables in rules](https://docs.gitlab.com/jobs/job_control.md#use-matrix-variables-in-rules).
- [Matrix expressions in needs:parallel:matrix](https://docs.gitlab.com/ci/matrix_expressions.md#matrix-expressions-in-needsparallelmatrix).

## release

Use release to create a [release](by-subject/gitlab/user/gitlab-user-project-releases.md).

The release job must have access to the [glab CLI](https://docs.gitlab.com/cli/),
which must be in the $PATH.

If you use the [Docker executor](https://docs.gitlab.com/runner/executors/docker/),
you can use this image from the GitLab container registry: registry.gitlab.com/gitlab-org/cli:latest

If you use the [Shell executor](https://docs.gitlab.com/runner/executors/shell/) or similar,
[install glab CLI](https://docs.gitlab.com/cli/#install-the-cli) on the server where the runner is registered.

Keyword type: Job keyword. You can use it only as part of a job.

Supported values: The release subkeys:

- tag_name
- tag_message (optional)
- name (optional)
- description
- ref (optional)
- milestones (optional)
- released_at (optional)
- assets:links (optional)

Example of release keyword:

```yaml
release_job:
  stage: release
  image: registry.gitlab.com/gitlab-org/cli:latest
  rules:
    - if: $CI_COMMIT_TAG                  # Run this job when a tag is created manually
  script:
    - echo "Running the release job."
  release:
    tag_name: $CI_COMMIT_TAG
    name: 'Release $CI_COMMIT_TAG'
    description: 'Release created using the CLI.'
```

This example creates a release:

- When you push a Git tag.
- When you add a Git tag in the UI at Code > Tags.

Additional details:

- Release jobs must include the script keyword. A release
  job can use the output from script commands. If you don't need the script, you can use a placeholder:

  ```yaml
  script:
    - echo "release job"
  ```

  For more details, see [issue 223856](https://gitlab.com/gitlab-org/gitlab/-/issues/223856), which aims to remove this restriction.
