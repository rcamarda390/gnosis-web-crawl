---
title: "Configuring runners: Prevent runners from revealing sensitive information"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/runners/configure_runners
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Configuring runners: Prevent runners from revealing sensitive information."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-runners-configure-runners.md
  - by-subject/gitlab/ci/gitlab-ci-runners-configure-runners-3.md
  - by-subject/gitlab/ci/gitlab-ci-runners-configure-runners-5.md
---

# Configuring runners

> Source: https://docs.gitlab.com/ci/runners/configure_runners · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Configuring runners: Prevent runners from revealing sensitive information.

## Prevent runners from revealing sensitive information

To ensure runners don't reveal sensitive information, you can configure them to only run jobs
on [protected branches](https://docs.gitlab.com/user/project/repository/branches/protected.md), or jobs that have [protected tags](https://docs.gitlab.com/user/project/protected_tags.md).

Runners configured to run jobs on protected branches can
[optionally run jobs in merge request pipelines](https://docs.gitlab.com/ci/pipelines/merge_request_pipelines.md#control-access-to-protected-variables-and-runners).

### For an instance runner

Prerequisites:

- You must be an administrator.

1. In the upper-right corner, select.
1. In the left sidebar, select >.
1. To the right of the runner you want to protect, select .
1. Select the checkbox.
1. Select.

### For a group runner

Prerequisites:

- You must have the Owner role for the group.

1. In the top bar, select and find your group.
1. In the left sidebar, select >.
1. To the right of the runner you want to protect, select .
1. Select the checkbox.
1. Select.

### For a project runner

Prerequisites:

- You must have the Owner role for the project.

1. In the top bar, select and find your project.
1. In the left sidebar, select >.
1. Expand.
1. To the right of the runner you want to protect, select .
1. Select the checkbox.
1. Select.

## Control jobs that a runner can run

You can use [tags](by-subject/gitlab/ci/gitlab-ci-yaml.md) to control the jobs a runner can run.
For example, you can specify the rails tag for runners that have the dependencies to run
Rails test suites.

GitLab CI/CD tags are different to Git tags. GitLab CI/CD tags are associated with runners.
Git tags are associated with commits.

## For an instance runner

Prerequisites:

- You must be an administrator.

To control the jobs that an instance runner can run:

1. In the upper-right corner, select.
1. In the left sidebar, select >.
1. To the right of the runner you want to edit, select .
1. Set the runner to run tagged or untagged jobs:
   - To run tagged jobs, in the field, enter the job tags separated with a comma. For example, macos, rails.
   - To run untagged jobs, select the checkbox.
1. Select.

## For a group runner

Prerequisites:

- You must have the Owner role for the group.

To control the jobs that a group runner can run:

1. In the top bar, select and find your group.
1. In the left sidebar, select >.
1. To the right of the runner you want to edit, select .
1. Set the runner to run tagged or untagged jobs:
   - To run tagged jobs, in the field, enter the job tags separated with a comma. For example, macos, ruby.
   - To run untagged jobs, select the checkbox.
1. Select.

## For a project runner

Prerequisites:

- You must have the Owner role for the project.

To control the jobs that a project runner can run:

1. In the top bar, select and find your project.
1. In the left sidebar, select >.
1. Expand.
1. To the right of the runner you want to edit, select .
1. Set the runner to run tagged or untagged jobs:
   - To run tagged jobs, in the field, enter the job tags separated with a comma. For example, macos, ruby.
   - To run untagged jobs, select the checkbox.
1. Select.
