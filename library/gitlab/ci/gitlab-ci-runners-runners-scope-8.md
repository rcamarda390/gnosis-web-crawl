---
title: "Manage runners: Determine the IP address of a runner"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/runners/runners_scope
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Manage runners: Determine the IP address of a runner."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-runners-runners-scope.md
  - by-subject/gitlab/ci/gitlab-ci-runners-runners-scope-7.md
---

# Manage runners

> Source: https://docs.gitlab.com/ci/runners/runners_scope · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Manage runners: Determine the IP address of a runner.

## Determine the IP address of a runner

To troubleshoot runner issues, you might need to know the runner's IP address.
GitLab stores and displays the IP address by viewing the source of the
HTTP requests when the runner polls for jobs.
GitLab automatically updates the runner's IP address whenever it is updated.

The IP address for instance runners and project runners can be found in
different places.

### Determine the IP address of an instance runner

Prerequisites:

- You must have administrator access to the instance.

To determine the IP address of an instance runner:

1. In the upper-right corner, select.
1. In the left sidebar, select >.
1. Find the runner in the list. The IP address is next to the disk icon .

Admin area showing the IP address column for an instance runner

### Determine the IP address of a project runner

To find the IP address of a runner for a project,
you must have the Owner role for the
project.

1. Go to the project's > and expand the section.
1. Select the runner name and find the column.

Runner details page showing the IP address field for a project runner

## Add maintenance notes to runner configuration

- Tier: Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

- [Introduced for groups and projects](https://gitlab.com/gitlab-org/gitlab/-/issues/422621) in GitLab 18.2.

You can add a maintenance note to document the runner. Users who can edit the runner
see the note when they view the runner details.

Use this feature to inform others about consequences or problems related to changing the runner configuration.

## Enable use of runner registration tokens in projects and groups

> [!warning]
> The option to pass runner registration tokens and support for certain configuration arguments is considered legacy
> and is not recommended.
> Use the [runner creation workflow](https://docs.gitlab.com/runner/register/#register-with-a-runner-authentication-token)
> to generate an authentication token to register runners. This process provides full
> traceability of runner ownership and enhances your runner fleet's security.
> For more information, see
> [Migrating to the new runner registration workflow](https://docs.gitlab.com/ci/runners/new_creation_workflow.md).

In GitLab 17.0 and later, the use of runner registration tokens is no longer recommended.

Prerequisites:

- Runner registration tokens must be [enabled](https://docs.gitlab.com/administration/settings/continuous_integration.md#control-runner-registration) in the area.

To enable the use of runner registration token in project and groups:

1. In the top bar, select and find your group.
1. In the left sidebar, select >.
1. Expand.
1. Turn on the toggle.
