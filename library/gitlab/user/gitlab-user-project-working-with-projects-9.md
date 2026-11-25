---
title: "Manage projects: Manage project access through LDAP groups"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/working_with_projects
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Manage projects: Manage project access through LDAP groups."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-working-with-projects.md
  - by-subject/gitlab/user/gitlab-user-project-working-with-projects-8.md
---

# Manage projects

> Source: https://docs.gitlab.com/user/project/working_with_projects · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Manage projects: Manage project access through LDAP groups.

## Manage project access through LDAP groups

You can [use LDAP to manage group membership](https://docs.gitlab.com/user/group/access_and_permissions.md#manage-group-memberships-with-ldap).

You cannot use LDAP groups to manage project access, but you can use the following workaround.

Prerequisites:

- You must [integrate LDAP with GitLab](https://docs.gitlab.com/administration/auth/ldap/_index.md).
- You must be an administrator.

1. [Create a group](by-subject/gitlab/user/gitlab-user-group.md) to track membership of your project.
1. [Set up LDAP synchronization](https://docs.gitlab.com/administration/auth/ldap/ldap_synchronization.md) for that group.
1. To use LDAP groups to manage access to a project,
   [add the LDAP-synchronized group as a member](https://docs.gitlab.com/user/group/manage.md) to the project.

## Project aliases

- Tier: Premium, Ultimate
- Offering: GitLab Self-Managed, GitLab Dedicated

GitLab repositories are usually accessed with a namespace and a project name. When migrating
frequently accessed repositories to GitLab, however, you can use project aliases to access those
repositories with the original name. Accessing repositories through a project alias reduces the risk
associated with migrating such repositories.

This feature is only available on Git over SSH. Also, only GitLab administrators can create project
aliases, and they can only do so through the API. For more information, see the
[Project Aliases API documentation](https://docs.gitlab.com/api/project_aliases.md).

After an administrator creates an alias for a project, you can use the alias to clone the
repository. For example, if an administrator creates the alias gitlab for the project
https://gitlab.com/gitlab-org/gitlab, you can clone the project with
git clone git@gitlab.com:gitlab.git instead of git clone git@gitlab.com:gitlab-org/gitlab.git.

## Related topics

- [Import and migrate to GitLab](by-subject/gitlab/user/gitlab-user-import.md).
- [Connect an external repository to GitLab CI/CD](by-subject/gitlab/ci/gitlab-ci-ci-cd-for-external-repos.md).
- [Fork a project](https://docs.gitlab.com/user/project/repository/forking_workflow.md#create-a-fork).
- Adjust [project visibility](by-subject/gitlab/user/gitlab-user-public-access.md) and [permissions](by-subject/gitlab/user/gitlab-user-project-settings.md).
- [Rules for project and group names](by-subject/gitlab/user/gitlab-user-reserved-names.md)
