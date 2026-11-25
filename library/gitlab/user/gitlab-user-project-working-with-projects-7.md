---
title: "Manage projects: Transfer a project"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/working_with_projects
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Manage projects: Transfer a project."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-working-with-projects.md
  - by-subject/gitlab/user/gitlab-user-project-working-with-projects-6.md
  - by-subject/gitlab/user/gitlab-user-project-working-with-projects-8.md
---

# Manage projects

> Source: https://docs.gitlab.com/user/project/working_with_projects · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Manage projects: Transfer a project.

## Transfer a project

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/499163) in GitLab 17.7 [with a feature flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named transfer_project_with_tags. Disabled by default.
- [Enabled on GitLab.com](https://gitlab.com/gitlab-org/gitlab/-/issues/499163) in GitLab 17.7. Feature flag removed.
- Asynchronous transfers for projects [introduced](https://gitlab.com/gitlab-org/gitlab/-/work_items/594575) in GitLab 18.11 [with a feature flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named groups_and_projects_async_transfer. Disabled by default.
- [Generally available](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/250913) in GitLab 19.4. Feature flag groups_and_projects_async_transfer removed.

Transfer a project to move it to a different group. Project transfers
move individual projects between any namespace in the same GitLab
instance.

You can transfer a project from:

- A personal namespace to a group
- A group to another group
- A group to a personal namespace

Prerequisites:

- The Maintainer or Owner role for the destination group.
- The Owner role of the project you want to transfer.
- Enable project creation for the destination group.

> [!note]
> You cannot transfer a project if it's archived or pending deletion.

To transfer a project:

1. In the top bar, select Search or go to and find your project.
1. In the left sidebar, select Settings > General.
1. Expand Advanced.
1. Under Transfer project, choose the namespace to transfer the project to.
1. Select Transfer project.
1. Enter the project's name and select Confirm.

After you confirm the transfer:

## Transfer a project (cont. 1)

- The project is transferred asynchronously.
- If the transfer succeeds, a confirmation email is sent to users who turned on the Moved project custom notification.
- If the transfer fails, no email is sent. The user who started the transfer gets a to-do item with the reason for the failure.
- The old project URL is redirected to the new project URL. Refresh the page to see the new project URL. For large projects, you must wait until the transfer completes before you can view the project under the destination namespace.

After you transfer a project, make sure you:

- Update local repository remotes to the new URLs.
- Verify project member access and permissions.
- Update package configurations and republish if necessary.
- Test CI/CD pipelines and integrations.
- Review and reassign security policies if necessary.

Administrators can transfer projects from the [Admin area](https://docs.gitlab.com/administration/admin_area.md#administering-projects).

## What data gets transferred

A project transfer includes:

- Project components:
  - Issues, merge requests, and issue threads
  - CI/CD pipelines and configurations
  - Dashboards and wikis
  - Repository code and Git history
  - Project access tokens
- Project members:
  - Direct project members and their roles
  - Pending membership invitations
- Automated adjustments:
  - New project labels are created if matching group labels do not exist
  - Epic copies are created in the destination group if necessary, with separate copies per project
    - When you transfer multiple projects
      with issues assigned to the same epic, separate copies of that epic are created in the destination
      group for each project.

> [!warning]
> Errors during the transfer process might cause data loss of project components or dependencies of end users.
