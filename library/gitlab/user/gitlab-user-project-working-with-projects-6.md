---
title: "Manage projects: Archive a project"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/working_with_projects
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Manage projects: Archive a project."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-working-with-projects.md
  - by-subject/gitlab/user/gitlab-user-project-working-with-projects-5.md
  - by-subject/gitlab/user/gitlab-user-project-working-with-projects-7.md
---

# Manage projects

> Source: https://docs.gitlab.com/user/project/working_with_projects · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Manage projects: Archive a project.

## Archive a project

- Pages removal [introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/343109) in GitLab 17.5.

Archive a project to make it read-only and preserve its data for future reference.

When you archive a project:

- The project becomes inactive and displays an Archived badge
- Most features become read-only, including repositories, issues, merge requests, and packages
- You cannot add members, create deploy tokens, add or edit webhooks, change the visibility,
  edit runners, or change CI/CD variables, integrations, or protected branches
- You cannot view CI/CD variables or integration settings
- You cannot delete container images or tags until you unarchive the project
- You can still revoke deploy tokens, remove runners, delete uploaded files, and remove sensitive data from the repository
- You can still run a [repository cleanup](https://docs.gitlab.com/user/project/repository/repository_size.md#clean-up-repository)
- With the API, you can still delete webhooks and turn off integrations
- The Protected branches settings section is hidden, but branch rules are still listed under Branch rules
- [External status check](https://docs.gitlab.com/user/project/merge_requests/status_checks.md) services cannot [set the status of a check](https://docs.gitlab.com/api/status_checks.md#set-status-of-an-external-status-check) on a merge request. The API returns a 403 Forbidden error.
- Fork relationships are removed and open merge requests from forks are closed
- Deployed Pages are removed along with custom domains
- Scheduled CI/CD pipelines stop running
- Pull mirroring stops

Prerequisites:

- You must be an administrator or have the Owner role for the project.

To archive a project:

1. In the top bar, select Search or go to and find your project.
1. On the project overview page, in the upper-right corner, select Actions .
1. Select Archive.

To archive a project from the Your work list view directly:

## Archive a project (cont. 1)

1. In the top bar, select Search or go to.
1. From the dropdown, select View all my projects.
1. In the Member tab, find the project you want to archive and select the vertical ellipsis .
1. Select Archive.

This action is also available on other list pages.

## Unarchive a project

When you unarchive a project:

- Read-only restrictions are removed
- The project is no longer marked as inactive
- Scheduled CI/CD pipelines resume automatically
- Pull mirroring resumes automatically

Projects that were archived as part of group archiving cannot be unarchived individually.
You must [unarchive the parent group](https://docs.gitlab.com/user/group/manage.md#unarchive-a-group) to unarchive all its projects and subgroups.

> [!note]
> Deployed Pages are not automatically restored. You must rerun the pipeline to restore Pages.

Prerequisites:

- You must be an administrator or have the Owner role for the project.

To unarchive a project:

1. In the top bar, select Search or go to and find your project.
1. On the project overview page, in the upper-right corner, select Actions .
1. Select Unarchive.

To unarchive a project from the Your work list view directly:

1. In the top bar, select Search or go to.
1. From the dropdown, select View all my projects.
1. In the Inactive tab, find the project you want to unarchive and select the vertical ellipsis .
1. Select Unarchive.

This action is also available on other list pages.
