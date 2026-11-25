---
title: "Manage projects: Known issues"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/working_with_projects
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Manage projects: Known issues."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-working-with-projects.md
  - by-subject/gitlab/user/gitlab-user-project-working-with-projects-7.md
  - by-subject/gitlab/user/gitlab-user-project-working-with-projects-9.md
---

# Manage projects

> Source: https://docs.gitlab.com/user/project/working_with_projects · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Manage projects: Known issues.

## Known issues

When transferring a project, keep the
following restrictions in mind.

For projects with inherited memberships:

- Members with [inherited membership](by-subject/gitlab/user/gitlab-user-project-members.md)
  in the project lose access unless they are also members of the destination group.
- The project inherits new member permissions from the destination group.

For projects where the container registry is enabled:

- On GitLab.com: You can only transfer projects within the same top-level group.
- On GitLab Self-Managed: The project must not contain [container images](https://docs.gitlab.com/user/packages/container_registry/_index.md#move-or-rename-container-registry-repositories).
- Projects with more than 1,000 container repositories cannot be transferred. For more information, see [Move or rename container registry repositories](https://docs.gitlab.com/user/packages/container_registry/_index.md#move-or-rename-container-registry-repositories).

For projects that use the package registry:

- If the root namespace changes, you must remove npm packages that follow the [naming convention](https://docs.gitlab.com/user/packages/npm_registry/_index.md#naming-convention) from the project. After you transfer the project, you can either:
  - Update the package scope with the new root namespace path, and publish it again to the project.
  - Republish the package to the project without updating the root namespace path, which causes the package to no longer follow the naming convention. If you republish the package without updating the root namespace path, it is not available for the [instance endpoint](https://docs.gitlab.com/user/packages/npm_registry/_index.md#install-from-an-instance).

For projects with a security policy:

- The project must not have a security policy. If a security policy is assigned to the project, it is automatically unassigned during the transfer.

For projects that use GitLab Secrets Manager:

## Known issues (cont. 1)

> [!warning]
> All secrets in GitLab Secrets Manager for the group, its subgroups, and its projects are
> [permanently deleted during the transfer](by-subject/gitlab/ci/gitlab-ci-secrets-secrets-manager.md).

For projects with name or path conflicts:

- A project cannot be transferred if the destination namespace already contains a project
  or subgroup with the same name or path. This includes projects
  pending deletion. To resolve the conflict, rename or remove the
  conflicting item in the destination namespace before you transfer the project.

When you transfer a project:

- The project [path changes](by-subject/gitlab/user/gitlab-user-project-repository.md). Make sure you change the URLs to the project components where necessary.

## Transfer a GitLab.com project to a different subscription tier

When you transfer a project from a namespace licensed for GitLab.com Premium or Ultimate to GitLab Free:

- [Project access tokens](https://docs.gitlab.com/user/project/settings/project_access_tokens.md) are revoked.
- [Pipeline subscriptions](by-subject/gitlab/ci/gitlab-ci-pipelines.md)
  and [test cases](https://docs.gitlab.com/ci/test_cases/_index.md) are deleted.

## Manage projects with the Actions menu

You can view a list of all your projects and
manage them with the Actions menu.

Prerequisites:

- You must have the required [project permissions](https://docs.gitlab.com/user/permissions.md#projects) to perform the action.

To manage projects with the Actions menu:

1. In the top bar, select Search or go to.
1. From the dropdown, select View all my projects.
1. On the Projects page, find your project and select the vertical ellipsis .
1. Select an action.

The following actions are available
depending on the state of your project:

| Project state    | Actions available |
|----------|-------------------------|
| Active   | Copy project ID, Edit, Archive, Transfer, Leave project, Delete |
| Archived | Copy project ID, Unarchive, Leave project, Delete |
| Pending deletion | Copy project ID, Restore, Leave project, Delete permanently |

## Add a compliance framework to a project

- Tier: Free, Premium, Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

You can add compliance frameworks to projects in a group that has a [compliance framework](https://docs.gitlab.com/user/compliance/compliance_frameworks/_index.md).
