---
title: "Manage runners: Create an instance runner with a registration token (deprecated)"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/runners/runners_scope
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Manage runners: Create an instance runner with a registration token (deprecated)."
relates_to: ["gitlab-ci-runners-runners-scope", "gitlab-ci-runners-runners-scope-3"]
---

# Manage runners

> Source: https://docs.gitlab.com/ci/runners/runners_scope · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Manage runners: Create an instance runner with a registration token (deprecated).

## Create an instance runner with a registration token (deprecated)

> [!warning]
> The option to pass runner registration tokens and support for certain configuration arguments is considered legacy
> and is not recommended.
> Use the [runner creation workflow](https://docs.gitlab.com/runner/register/#register-with-a-runner-authentication-token)
> to generate an authentication token to register runners. This process provides full
> traceability of runner ownership and enhances your runner fleet's security.
> For more information, see
> [Migrating to the new runner registration workflow](new_creation_workflow.md).

Prerequisites:

- Runner registration tokens must be [enabled](../../administration/settings/continuous_integration.md#control-runner-registration) in the **Admin** area.
- You must be an administrator.

To create an instance runner:

1. In the upper-right corner, select **Admin**.
1. In the left sidebar, select **CI/CD** > **Runners**.
1. Select **Register an instance runner**.
1. Copy the registration token.
1. [Register the runner](https://docs.gitlab.com/runner/register/#register-with-a-runner-registration-token-legacy).

## Pause or resume an instance runner

Prerequisites:

- You must be an administrator.

You can pause a runner so that it does not accept jobs from groups and projects in the GitLab instance.

1. In the upper-right corner, select **Admin**.
1. In the left sidebar, select **CI/CD** > **Runners**.
1. In the search box, enter the runner description or filter the runner list.
1. In the runner list, to the right of the runner:
   - To pause the runner, select **Pause** ({{< icon name="pause" >}}).
   - To resume the runner, select **Resume** ({{< icon name="play" >}}).

## Delete instance runners

Prerequisites:

- You must be an administrator.

When you delete an instance runner, it is permanently deleted from the GitLab instance and can
no longer be used by groups and projects. If you want to temporarily stop the runner from accepting
jobs, you can [pause](#pause-or-resume-an-instance-runner) the runner instead.

To delete a single or multiple instance runners:

1. In the upper-right corner, select **Admin**.
1. In the left sidebar, select **CI/CD** > **Runners**.
1. In the search box, enter the runner description or filter the list of runners.
1. Delete the instance runner:
   - To delete a single runner, next to the runner, select **Delete runner** ({{< icon name="remove" >}}).
   - To delete multiple instance runners, select the checkbox for each runner and select **Delete selected**.
   - To delete all runners, select the checkbox at the top of the runner list and select **Delete selected**.
1. Select **Permanently delete runner**.

## Enable instance runners for a project

On GitLab.com, [instance runners](_index.md) are enabled in all projects by
default.

On GitLab Self-Managed, an administrator can
[enable them for all new projects](../../administration/settings/continuous_integration.md#enable-instance-runners-for-new-projects).

For existing projects, an administrator must
[install](https://docs.gitlab.com/runner/install/) and
[register](https://docs.gitlab.com/runner/register/) them.

To enable instance runners for a project:

1. In the top bar, select **Search or go to** and find your project.
1. In the left sidebar, select **Settings** > **CI/CD**.
1. Expand **Runners**.
1. Enable the **Turn on instance runners for this project** toggle.

## Enable instance runners for a group

To enable instance runners for a group:

1. In the top bar, select **Search or go to** and find your group.
1. In the left sidebar, select **Settings** > **CI/CD**.
1. Expand **Runners**.
1. Enable the **Turn on instance runners for this group** toggle.
