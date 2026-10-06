---
title: "Manage projects: Known issues"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/working_with_projects
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Manage projects: Known issues."
relates_to: ["gitlab-user-project-working-with-projects", "gitlab-user-project-working-with-projects-6", "gitlab-user-project-working-with-projects-8"]
---

# Manage projects

> Source: https://docs.gitlab.com/user/project/working_with_projects · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Manage projects: Known issues.

## Known issues

When transferring a project, keep the
following restrictions in mind.

For projects with inherited memberships:

- Members with [inherited membership](members/_index.md#membership-types)
  in the project lose access unless they are also members of the destination group.
- The project inherits new member permissions from the destination group.

For projects where the container registry is enabled:

- On GitLab.com: You can only transfer projects within the same top-level group.
- On GitLab Self-Managed: The project must not contain [container images](../packages/container_registry/_index.md#move-or-rename-container-registry-repositories).
- Projects with more than 1,000 container repositories cannot be transferred. For more information, see [Move or rename container registry repositories](../packages/container_registry/_index.md#move-or-rename-container-registry-repositories).

For projects that use the package registry:

- If the root namespace changes, you must remove npm packages that follow the [naming convention](../packages/npm_registry/_index.md#naming-convention) from the project. After you transfer the project, you can either:
  - Update the package scope with the new root namespace path, and publish it again to the project.
  - Republish the package to the project without updating the root namespace path, which causes the package to no longer follow the naming convention. If you republish the package without updating the root namespace path, it is not available for the [instance endpoint](../packages/npm_registry/_index.md#install-from-an-instance).

For projects with a security policy:

- The project must not have a security policy. If a security policy is assigned to the project, it is automatically unassigned during the transfer.

For projects that use GitLab Secrets Manager:

## Known issues (cont. 1)

> [!warning]
> All secrets in GitLab Secrets Manager for the group, its subgroups, and its projects are
> [permanently deleted during the transfer](../../ci/secrets/secrets_manager/_index.md#transfer-of-a-project-or-group).

For projects with name or path conflicts:

- A project cannot be transferred if the destination namespace already contains a project
  or subgroup with the same name or path. This includes projects
  [pending deletion](#delete-a-project). To resolve the conflict, rename or remove the
  conflicting item in the destination namespace before you transfer the project.

When you transfer a project:

- The project [path changes](repository/_index.md#repository-path-changes). Make sure you change the URLs to the project components where necessary.

## Transfer a GitLab.com project to a different subscription tier

When you transfer a project from a namespace licensed for GitLab.com Premium or Ultimate to GitLab Free:

- [Project access tokens](settings/project_access_tokens.md) are revoked.
- [Pipeline subscriptions](../../ci/pipelines/_index.md#trigger-a-pipeline-when-an-upstream-project-is-rebuilt)
  and [test cases](../../ci/test_cases/_index.md) are deleted.

## Manage projects with the Actions menu

You can view a list of all your projects and
manage them with the **Actions** menu.

Prerequisites:

- You must have the required [project permissions](../permissions.md#projects) to perform the action.

To manage projects with the **Actions** menu:

1. In the top bar, select **Search or go to**.
1. From the dropdown, select **View all my projects**.
1. On the **Projects** page, find your project and select the vertical ellipsis ({{< icon name="ellipsis_v" >}}).
1. Select an action.

The following actions are available
depending on the state of your project:

| Project state    | Actions available |
|----------|-------------------------|
| Active   | **Copy project ID**, **Edit**, **Archive**, **Transfer**, **Leave project**, **Delete** |
| Archived | **Copy project ID**, **Unarchive**, **Leave project**, **Delete** |
| Pending deletion | **Copy project ID**, **Restore**, **Leave project**, **Delete permanently** |
