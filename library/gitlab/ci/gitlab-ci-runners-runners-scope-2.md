---
title: "Manage runners: Pause or resume an instance runner"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/runners/runners_scope
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Manage runners: Pause or resume an instance runner."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-runners-runners-scope.md
  - by-subject/gitlab/ci/gitlab-ci-runners-runners-scope-3.md
---

# Manage runners

> Source: https://docs.gitlab.com/ci/runners/runners_scope · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Manage runners: Pause or resume an instance runner.

## Pause or resume an instance runner

Prerequisites:

- You must be an administrator.

You can pause a runner so that it does not accept jobs from groups and projects in the GitLab instance.

1. In the upper-right corner, select.
1. In the left sidebar, select >.
1. In the search box, enter the runner description or filter the runner list.
1. In the runner list, to the right of the runner:
   - To pause the runner, select .
   - To resume the runner, select .

## Delete instance runners

Prerequisites:

- You must be an administrator.

When you delete an instance runner, it is permanently deleted from the GitLab instance and can
no longer be used by groups and projects. If you want to temporarily stop the runner from accepting
jobs, you can pause the runner instead.

To delete a single or multiple instance runners:

1. In the upper-right corner, select.
1. In the left sidebar, select >.
1. In the search box, enter the runner description or filter the list of runners.
1. Delete the instance runner:
   - To delete a single runner, next to the runner, select .
   - To delete multiple instance runners, select the checkbox for each runner and select.
   - To delete all runners, select the checkbox at the top of the runner list and select.
1. Select.

## Enable instance runners for a project

On GitLab.com, [instance runners](by-subject/gitlab/ci/gitlab-ci-runners.md) are enabled in all projects by
default.

On GitLab Self-Managed, an administrator can
[enable them for all new projects](https://docs.gitlab.com/administration/settings/continuous_integration.md#enable-instance-runners-for-new-projects).

For existing projects, an administrator must
[install](https://docs.gitlab.com/runner/install/) and
[register](https://docs.gitlab.com/runner/register/) them.

To enable instance runners for a project:

1. In the top bar, select and find your project.
1. In the left sidebar, select >.
1. Expand.
1. On the tab, enable the toggle.

## Enable instance runners for a group

To enable instance runners for a group:

1. In the top bar, select and find your group.
1. In the left sidebar, select >.
1. Expand.
1. Turn on the toggle.

## Disable instance runners for a project

You can disable instance runners for individual projects or for groups.
You must have the Owner role for the project
or group.

To disable instance runners for a project:

1. In the top bar, select and find your project.
1. In the left sidebar, select >.
1. Expand.
1. On the tab, turn off the toggle.

Instance runners are automatically disabled for a project:

- If the instance runners setting for the parent group is disabled, and
- If overriding this setting is not permitted for projects.

## Disable instance runners for a group

To disable instance runners for a group:

1. In the top bar, select and find your group.
1. In the left sidebar, select >.
1. Expand.
1. Turn off the toggle.
1. Optional. To allow instance runners to be enabled for individual projects or subgroups,
   select.
