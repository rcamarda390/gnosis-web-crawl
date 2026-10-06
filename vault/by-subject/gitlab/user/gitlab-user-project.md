---
title: "Create a project"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Create a project."
relates_to: ["gitlab-user-project-2"]
---

# Create a project

> Source: https://docs.gitlab.com/user/project · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Create a project.

{{< details >}}

- Tier: Free, Premium, Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

{{< /details >}}

You have different options to create a project. You can create a blank project, create a project
from built-in or custom templates, or [create a project with `git push`](../../topics/git/project.md).

## Create a blank project

To create a blank project:

1. In the upper-right corner, select **Create new** ({{< icon name="plus" >}}) and **New project/repository**.
1. Select **Create blank project**.
1. Enter the project details:
   1. **Project name**: Enter the name of your project.
      For more information, see [naming rules](../reserved_names.md#rules-for-usernames-project-and-group-names-and-slugs).
   1. **Project slug**: Enter the path to your project. GitLab uses the slug as the URL path.
   1. **Project deployment target (optional)**: If you want to deploy your project to a specific environment,
      select the relevant deployment target.
   1. **Visibility Level**: Select the appropriate visibility level.
      See the [viewing and access rights](../public_access.md) for users.
   1. **Initialize repository with a README**: Select this option to initialize the Git repository,
      create a default branch, and enable cloning of this project's repository.
   1. **Enable Static Application Security Testing (SAST)**: Select this option to analyze the
      source code for known security vulnerabilities.
   1. **Enable Secret Detection**: Select this option to analyze the
      source code for secrets and credentials to prevent unauthorized access.
1. Select **Create project**.

## Create a project from a built-in template

Built-in templates populate a new project with files to help you get started.
These templates are sourced from the [`project-templates`](https://gitlab.com/gitlab-org/project-templates)
and [`pages`](https://gitlab.com/pages) groups.
Anyone can contribute to built-in project templates.

Administrators and group Owners can [control built-in template availability](../group/manage.md#control-built-in-project-templates)
when creating projects.

To create a project from a built-in template:

1. In the upper-right corner, select **Create new** ({{< icon name="plus" >}}) and **New project/repository**.
1. Select **Create from template**.
1. Select the **Built-in** tab.
1. From the list of templates:
   - To preview a template, select **Preview**.
   - To use a template, select **Use template**.
1. Enter the project details:
   - **Project name**: Enter the name of your project.
   - **Project slug**: Enter the path to your project. GitLab uses the slug as the URL path.
   - **Project description (optional)** Enter a description for your project.
     The character limit is 500.
   - **Visibility Level**: Select the appropriate visibility level.
     See the [viewing and access rights](../public_access.md) for users.
1. Select **Create project**.

> [!note]
> If a user creates a project from a template, or [imports a project](settings/import_export.md#import-a-project-and-its-data),
> they are shown as the author of the imported items, which retain the original timestamp from the template or import.
> This can make items appear as if they were created before the user's account existed.

Imported objects are labeled as `By <username> on <timestamp>`.
Before GitLab 17.1, the label was suffixed with `(imported from GitLab)`.
