---
title: "Manage projects"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/working_with_projects
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Manage projects."
relates_to: ["gitlab-user-project-working-with-projects-2"]
---

# Manage projects

> Source: https://docs.gitlab.com/user/project/working_with_projects · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Manage projects.

{{< details >}}

- Tier: Free, Premium, Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

{{< /details >}}

Most work in GitLab is done in a [project](_index.md). Files and
code are saved in projects, and most features are in the scope of projects.

## Project overview

When you select a project, the **Project overview** page shows the project contents:

- Files in the repository
- Project information (description)
- Topics
- Badges
- Number of stars, forks, commits, branches, tags, releases, and environments in the project
  - The commit count is calculated from the project's default branch, not from all branches
- Project storage size
- Optional files and configurations
- `README` or index file
  - Wiki page
  - License
  - Changelog
  - Contributing guidelines
  - Kubernetes cluster
  - CI/CD configuration
  - Integrations
  - GitLab Pages
- Creation date

For public projects, and members of internal and private projects
with [permissions to view the project's code](../permissions.md#project-permissions),
the project overview page shows:

- A [`README` or index file](repository/files/_index.md#readme-and-index-files).
- A list of directories in the project's repository.

For users without permission to view the project's code, the overview page shows:

- The wiki homepage.
- The list of issues in the project.

You can access a project by using its ID instead of its name at `https://gitlab.example.com/projects/<id>`.
For example, if in your personal namespace `alex` you have a project `my-project` with the ID `123456`,
you can access the project either at `https://gitlab.example.com/alex/my-project` or `https://gitlab.example.com/projects/123456`.

> [!note]
> In GitLab 17.5 and later, you can also use `https://gitlab.example.com/-/p/<id>` for this endpoint.

## Find the Project ID

You might need the project ID if you want to interact with the project using the [GitLab API](../../api/_index.md).

To find the project ID:

1. In the top bar, select **Search or go to** and find your project.
1. On the project overview page, in the upper-right corner, select **Actions** ({{< icon name="ellipsis_v" >}}).
1. Select **Copy project ID**.

## View projects

Use the **Projects** list to view:

- All the projects on an instance
- The projects you work with or own
- Inactive projects, including archived projects and projects pending deletion

## Explore all projects on an instance

{{< history >}}

- Trending projects tab [removed](https://gitlab.com/groups/gitlab-org/-/work_items/18493) in GitLab 19.0. Feature flags `retire_trending_projects` enabled by default.
- Feature flag `retire_trending_projects` removed in GitLab 19.1.

{{< /history >}}

View all projects on your GitLab instance. Filter the
list by active and inactive projects:

- Active projects are projects with recent activity
  or ongoing development.
- Inactive projects are projects that are archived or
  scheduled for deletion.

If you are not authenticated,
the list shows public projects only.

To view the projects on your GitLab instance:

1. In the top bar, select **Search or go to**.
1. Select **Explore**.
1. Optional. Select a tab to filter which projects are displayed.
