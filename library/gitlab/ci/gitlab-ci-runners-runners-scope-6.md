---
title: "Manage runners: Create a project runner with a registration token (deprecated)"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/runners/runners_scope
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Manage runners: Create a project runner with a registration token (deprecated)."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-runners-runners-scope.md
  - by-subject/gitlab/ci/gitlab-ci-runners-runners-scope-5.md
  - by-subject/gitlab/ci/gitlab-ci-runners-runners-scope-7.md
---

# Manage runners

> Source: https://docs.gitlab.com/ci/runners/runners_scope · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Manage runners: Create a project runner with a registration token (deprecated).

## Create a project runner with a registration token (deprecated)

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
- You must have the Maintainer or Owner role for the project.

To create a project runner:

1. [Install GitLab Runner](https://docs.gitlab.com/runner/install/).
1. In the top bar, select and find your project.
1. In the left sidebar, select >.
1. Expand.
1. Select and note the token. For the URL, select.
1. [Register the runner](https://docs.gitlab.com/runner/register/#register-with-a-runner-registration-token-legacy).

The runner is now enabled for the project.

## Pause or resume a project runner

Prerequisites:

- You must be an administrator, or have the Maintainer role for the project.

You can pause a project runner so that it does not accept jobs from projects it's assigned to
in the GitLab instance.

1. In the top bar, select and find your project.
1. In the left sidebar, select >.
1. Expand.
1. On the tab, find the runner.
1. To the right of the runner:
   - To pause the runner, select .
   - To resume the runner, select .

## Delete a project runner

Prerequisites:

- You must be an administrator, or have the Maintainer role for the project.
- You cannot delete a project runner that is assigned to more than one project. Before you can delete the runner, you must disable it in all projects where it is enabled.

When you delete a project runner, it is permanently deleted from the GitLab instance and can
no longer be used by projects. If you want to temporarily stop the runner from accepting
jobs, you can pause the runner instead.

When you delete a runner, its configuration still exists in the runner host's config.toml file.
If the deleted runner's configuration is still present in this file, the runner host continues to contact GitLab.
To prevent unnecessary API traffic, you must also
[unregister the deleted runner](https://docs.gitlab.com/runner/commands/#gitlab-runner-unregister).

1. In the top bar, select and find the project.
1. Select >.
1. Expand.
1. On the tab, find the runner.
1. To the right of the runner, select .
1. Select.

## Enable a project runner for a different project

After a project runner is created, you can enable it for other projects.

Prerequisites:
You must have the Maintainer or Owner role for:

- The project where the runner is already enabled.
- The project where you want to enable the runner.
- The project runner must not be locked.

To enable a project runner for a project:

1. In the top bar, select and find your project.
1. In the left sidebar, select >.
1. Expand.
1. On the tab, next to the runner, select .

You can edit a project runner from any of the projects it's enabled for.
The modifications, which include unlocking and editing tags and the description,
affect all projects that use the runner.

An administrator can [enable the runner for multiple projects](https://docs.gitlab.com/administration/settings/continuous_integration.md#share-project-runners-with-multiple-projects).
