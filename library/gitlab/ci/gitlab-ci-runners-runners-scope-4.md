---
title: "Manage runners: Create a group runner with a registration token (deprecated)"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/runners/runners_scope
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Manage runners: Create a group runner with a registration token (deprecated)."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-runners-runners-scope.md
  - by-subject/gitlab/ci/gitlab-ci-runners-runners-scope-3.md
  - by-subject/gitlab/ci/gitlab-ci-runners-runners-scope-5.md
---

# Manage runners

> Source: https://docs.gitlab.com/ci/runners/runners_scope · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Manage runners: Create a group runner with a registration token (deprecated).

## Create a group runner with a registration token (deprecated)

- Path changed from Settings > CI/CD > Runners.

> [!warning]
> The option to pass runner registration tokens and support for certain configuration arguments is considered legacy
> and is not recommended.
> Use the [runner creation workflow](https://docs.gitlab.com/runner/register/#register-with-a-runner-authentication-token)
> to generate an authentication token to register runners. This process provides full
> traceability of runner ownership and enhances your runner fleet's security.
> For more information, see
> [Migrating to the new runner registration workflow](https://docs.gitlab.com/ci/runners/new_creation_workflow.md).

Prerequisites:

- Runner registration tokens must be enabled in the top-level group.
- You must have the Owner role for the group.

To create a group runner:

1. [Install GitLab Runner](https://docs.gitlab.com/runner/install/).
1. In the top bar, select and find your group.
1. In the left sidebar, select >.
1. In the upper-right corner, select.
1. Select.
   These instructions include the token, URL, and a command to register a runner.

Alternately, you can copy the registration token and follow the documentation for
how to [register a runner](https://docs.gitlab.com/runner/register/#register-with-a-runner-registration-token-legacy).

## View group runners

Prerequisites:

- You must have the Maintainer or Owner role for the group.

You can view all runners for a group and its subgroups and projects.
You can do this for GitLab Self-Managed or for GitLab.com.

1. In the top bar, select and find your group.
1. In the left sidebar, select >.

#### Filter group runners to show only inherited

You can choose to show all runners in the list, or show only
those that are inherited from the instance or other groups.

By default, only those that are inherited are shown.

To show all runners available in the instance, including instance runners and
those in other groups:

1. In the top bar, select and find your group.
1. In the left sidebar, select >.
1. Above the list, turn off the toggle.

## Pause or resume a group runner

Prerequisites:

- You must be an administrator or have the Owner role for the group.

You can pause a runner so that it does not accept jobs from subgroups and projects in the GitLab
instance. If you pause a group runner that is used by multiple projects, the runner pauses for all projects.

1. In the top bar, select and find your group.
1. In the left sidebar, select >.
1. In the search box, enter the runner description or filter the runner list.
1. In the runner list, to the right of the runner:
   - To pause the runner, select .
   - To resume the runner, select .

## Delete a group runner

Prerequisites:

- You must be an administrator or have the Owner role for the group.

When you delete a group runner, it is permanently deleted from the GitLab instance and can
no longer be used by subgroups and projects. If you want to temporarily stop the runner from accepting
jobs, you can pause the runner instead.

To delete a single or multiple group runners:

1. In the top bar, select and find your group.
1. In the left sidebar, select >.
1. In the search box, enter the runner description or filter the list of runners.
1. Delete the group runner:
   - To delete a single runner, next to the runner, select .
   - To delete multiple instance runners, select the checkbox for each runner and select.
   - To delete all runners, select the checkbox at the top of the runner list and select.
1. Select.
