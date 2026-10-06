---
title: "Manage projects: View project activity"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/working_with_projects
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Manage projects: View project activity."
relates_to: ["gitlab-user-project-working-with-projects", "gitlab-user-project-working-with-projects-2", "gitlab-user-project-working-with-projects-4"]
---

# Manage projects

> Source: https://docs.gitlab.com/user/project/working_with_projects · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Manage projects: View project activity.

## View project activity

You can view the most recent actions taken in a project:

1. In the top bar, select **Search or go to** and find your project.
1. In the left sidebar, select **Manage** > **Activity**.
1. Optional. To filter activity by contribution type, select a tab:

   - **All**: All contributions by project members.
   - **Push events**: Push events in the project.
   - **Merge events**: Accepted merge requests in the project.
   - **Issue events**: Issues opened and closed in the project.
   - **Comments**: Comments posted by project members.
   - **Designs**: Designs added, updated, and removed in the project.
   - **Team**: Members who joined and left the project.

1. Optional. To subscribe to an RSS feed of this activity, select the feed symbol
   ({{< icon name="rss" >}}).

GitLab removes project activity events older than three years from the events table for performance reasons.

## Filter projects by language

You can filter projects by the programming language they use. To do this:

1. In the top bar, select **Search or go to**.
1. Select either:
   - **View all your projects**, to filter your projects.
   - **Explore**, to filter all projects you can access.
1. Above the list of projects, select **Search or filter results**.
1. From the **Language** dropdown list, select the language you want to filter projects by.

A list of projects that use the selected language is displayed.

## Star a project

You can star projects you use frequently to make them easier to find.

To star a project:

1. In the top bar, select **Search or go to** and find your project.
1. In the upper-right corner of the page, select **Star**.

## Leave a project

When you leave a project:

- You are no longer a project member and cannot contribute.
- All the issues and merge requests that were assigned
  to you are unassigned.

Prerequisites:

- You can leave a project this way only when a project is part of a group under a [group namespace](../namespace/_index.md).
- You must be a [direct member](members/_index.md#membership-types) of the project.

To leave a project:

1. In the top bar, select **Search or go to** and find your project.
1. On the project overview page, in the upper-right corner, select **Actions** ({{< icon name="ellipsis_v" >}}).
1. Select **Leave project**, then **Leave project** again.

To leave a project from the **Your work** list view directly:

1. In the top bar, select **Search or go to**.
1. Select **View all my projects**.
1. In the **Member** tab, find the project you want to leave and select the vertical ellipsis ({{< icon name="ellipsis_v" >}}).
1. Select **Leave project**.

This action is also available on other list pages.

## Edit a project

Use the project general settings to edit your project details.

Prerequisites:

- You must have the Maintainer or Owner role for the project.

1. In the top bar, select **Search or go to** and find your project.
1. In the left sidebar, select **Settings** > **General**.
1. In the **Project name** text box, enter your project name. See the [limitations on project names](../reserved_names.md).
1. Optional. In the **Project description** text box, enter your project description. The description is limited to 2,000 characters.
   Components published in the CI/CD catalog require a project description.
1. Select **Save changes**.

## Rename a repository

A project's repository name defines its URL.

Prerequisites:

- You must be an administrator or have the Maintainer or Owner role for the project.

> [!note]
> When you change the repository path, users might experience issues if they push to, or pull from, the old URL.
> For more information on redirect duration and its side-effects, see
> [redirects when renaming repositories](repository/_index.md#repository-path-changes).

To rename a repository:

1. In the top bar, select **Search or go to** and find your project.
1. In the left sidebar, select **Settings** > **General**.
1. Expand **Advanced**.
1. In the **Change path** text box, edit the path.
1. Select **Change path**.
