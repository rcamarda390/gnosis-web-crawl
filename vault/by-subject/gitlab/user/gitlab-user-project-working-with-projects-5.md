---
title: "Manage projects: Delete a project immediately"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/working_with_projects
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Manage projects: Delete a project immediately."
relates_to: ["gitlab-user-project-working-with-projects", "gitlab-user-project-working-with-projects-4", "gitlab-user-project-working-with-projects-6"]
---

# Manage projects

> Source: https://docs.gitlab.com/user/project/working_with_projects · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Manage projects: Delete a project immediately.

## Delete a project immediately

{{< history >}}

- [Moved](https://gitlab.com/groups/gitlab-org/-/work_items/17208) from GitLab Premium to GitLab Free in GitLab 18.0.

{{< /history >}}

If you do not want to wait for the configured retention period to delete a project,
you can delete the project immediately.

Prerequisites:

- You must have the Owner role for a project.
- You have [scheduled the project for deletion](#delete-a-project).

To permanently delete a project scheduled for deletion:

1. In the top bar, select **Search or go to** and find your project.
1. On the project overview page, in the upper-right corner, select **Actions** ({{< icon name="ellipsis_v" >}}).
1. Select **Delete permanently**.
1. On the confirmation dialog, enter the project name and select **Yes, delete project**.

This action deletes the project and all related resources, including issues and merge requests.

### Restore a project

{{< history >}}

- [Moved](https://gitlab.com/groups/gitlab-org/-/work_items/17208) from GitLab Premium to GitLab Free in 18.0.
- [Enabled for projects in personal namespaces](https://gitlab.com/gitlab-org/gitlab/-/issues/536244) in GitLab 18.0.

{{< /history >}}

Prerequisites:

- You must have the Owner role for the project.

To restore a project pending deletion:

1. In the top bar, select **Search or go to** and find your project.
1. On the project overview page, in the upper-right corner, select **Actions** ({{< icon name="ellipsis_v" >}}).
1. Select **Restore**.

## Archive a project

{{< history >}}

- Pages removal [introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/343109) in GitLab 17.5.

{{< /history >}}

Archive a project to make it read-only and preserve its data for future reference.

When you archive a project:

- The project becomes inactive and displays an `Archived` badge
- Most features become read-only, including repositories, issues, merge requests, and packages
- Fork relationships are removed and open merge requests from forks are closed
- Deployed Pages are removed along with custom domains
- Scheduled CI/CD pipelines stop running
- Pull mirroring stops

Prerequisites:

- You must be an administrator or have the Owner role for the project.

To archive a project:

1. In the top bar, select **Search or go to** and find your project.
1. On the project overview page, in the upper-right corner, select **Actions** ({{< icon name="ellipsis_v" >}}).
1. Select **Archive**.

To archive a project from the **Your work** list view directly:

1. In the top bar, select **Search or go to**.
1. From the dropdown, select **View all my projects**.
1. In the **Member** tab, find the project you want to archive and select the vertical ellipsis ({{< icon name="ellipsis_v" >}}).
1. Select **Archive**.

This action is also available on other list pages.

## Unarchive a project

When you unarchive a project:

- Read-only restrictions are removed
- The project is no longer marked as inactive
- Scheduled CI/CD pipelines resume automatically
- Pull mirroring resumes automatically

Projects that were archived as part of group archiving cannot be unarchived individually.
You must [unarchive the parent group](../group/manage.md#unarchive-a-group) to unarchive all its projects and subgroups.

> [!note]
> Deployed Pages are not automatically restored. You must rerun the pipeline to restore Pages.

Prerequisites:

- You must be an administrator or have the Owner role for the project.

To unarchive a project:

1. In the top bar, select **Search or go to** and find your project.
1. On the project overview page, in the upper-right corner, select **Actions** ({{< icon name="ellipsis_v" >}}).
1. Select **Unarchive**.

To unarchive a project from the **Your work** list view directly:

1. In the top bar, select **Search or go to**.
1. From the dropdown, select **View all my projects**.
1. In the **Inactive** tab, find the project you want to unarchive and select the vertical ellipsis ({{< icon name="ellipsis_v" >}}).
1. Select **Unarchive**.

This action is also available on other list pages.
