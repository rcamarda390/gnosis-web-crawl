---
title: "Manage projects: Delete a project (cont. 1)"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/working_with_projects
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Manage projects: Delete a project (cont. 1)."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-working-with-projects.md
  - by-subject/gitlab/user/gitlab-user-project-working-with-projects-4.md
  - by-subject/gitlab/user/gitlab-user-project-working-with-projects-6.md
---

# Manage projects

> Source: https://docs.gitlab.com/user/project/working_with_projects · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Manage projects: Delete a project (cont. 1).

## Delete a project (cont. 1)

When a project is marked for deletion, scheduled CI/CD pipelines stop running, and the project
becomes read-only.
You can still view its contents, but you cannot add members, create or delete content, share it
with other groups, create deploy tokens, add or edit webhooks, change the visibility,
edit runners, or change CI/CD variables, integrations, or protected branches.
You also cannot view CI/CD variables or integration settings.
You can still revoke deploy tokens, remove runners, delete uploaded files, and remove sensitive data from the repository.
You can also run a [repository cleanup](https://docs.gitlab.com/user/project/repository/repository_size.md#clean-up-repository).
With the API, you can also delete webhooks and turn off integrations.
The Protected branches settings section is hidden, but branch rules are still listed under Branch rules.
[External status check](https://docs.gitlab.com/user/project/merge_requests/status_checks.md) services cannot [set the status of a check](https://docs.gitlab.com/api/status_checks.md#set-status-of-an-external-status-check) on a merge request. The API returns 403 Forbidden.
To make the project writable again, restore it.

> [!warning]
> If the user who scheduled the project deletion regains Owner role or administrator access before the job runs, then the job removes the project permanently.

You can also [delete projects using the Rails console](by-subject/gitlab/user/gitlab-user-project-troubleshooting.md).

## Delete a project immediately

- [Moved](https://gitlab.com/groups/gitlab-org/-/work_items/17208) from GitLab Premium to GitLab Free in GitLab 18.0.

If you do not want to wait for the configured retention period to delete a project,
you can delete the project immediately.

Prerequisites:

- You must have the Owner role for a project.
- You have scheduled the project for deletion.

To permanently delete a project scheduled for deletion:

1. In the top bar, select Search or go to and find your project.
1. On the project overview page, in the upper-right corner, select Actions .
1. Select Delete permanently.
1. On the confirmation dialog, enter the project name and select Yes, delete project.

This action deletes the project and all related resources, including issues and merge requests.

### Restore a project

- [Moved](https://gitlab.com/groups/gitlab-org/-/work_items/17208) from GitLab Premium to GitLab Free in GitLab 18.0.
- [Enabled](https://gitlab.com/gitlab-org/gitlab/-/issues/536244) for projects in personal namespaces in GitLab 18.0.

Prerequisites:

- You must have the Owner role for the project.

To restore a project pending deletion:

1. In the top bar, select Search or go to and find your project.
1. On the project overview page, in the upper-right corner, select Actions .
1. Select Restore.
