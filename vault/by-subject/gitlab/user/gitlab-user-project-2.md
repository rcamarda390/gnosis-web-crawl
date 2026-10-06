---
title: "Create a project: Create a project from the HIPAA Audit Protocol template"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Create a project: Create a project from the HIPAA Audit Protocol template."
relates_to: ["gitlab-user-project", "gitlab-user-project-3"]
---

# Create a project

> Source: https://docs.gitlab.com/user/project · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Create a project: Create a project from the HIPAA Audit Protocol template.

## Create a project from the HIPAA Audit Protocol template

The HIPAA Audit Protocol template contains issues for audit inquiries in the
HIPAA Audit Protocol published by the U.S Department of Health and Human Services.

To create a project from the HIPAA Audit Protocol template:

1. In the upper-right corner, select **Create new** ({{< icon name="plus" >}}) and **New project/repository**.
1. Select **Create from template**.
1. Select the **Built-in** tab.
1. Locate the **HIPAA Audit Protocol** template:
   - To preview the template, select **Preview**.
   - To use the template, select **Use template**.
1. Enter the project details:
   - **Project name**: Enter the name of your project.
   - **Project slug**: Enter the path to your project. GitLab uses the slug as the URL path.
   - **Project description (optional)** Enter a description for your project.
     The character limit is 500.
   - **Visibility Level**: Select the appropriate visibility level.
     See the [viewing and access rights](../public_access.md) for users.
1. Select **Create project**.

## Create a project from a custom template

{{< history >}}

- Group selector for browsing group templates outside a group context [introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/590012)
  in GitLab 18.11 [with a feature flag](../../administration/feature_flags/_index.md) named `constrain_group_project_templates`. Disabled by default.
- Group selector for browsing group templates outside a group context [generally available](https://gitlab.com/gitlab-org/gitlab/-/issues/586332) in GitLab 19.0. Feature flag `constrain_group_project_templates` removed.

{{< /history >}}

Custom project templates are available for your [instance](../../administration/project_templates.md)
and [group](../group/custom_project_templates.md).

To create a project from a custom template:

1. In the upper-right corner, select **Create new** ({{< icon name="plus" >}}) and **New project/repository**.
1. Select **Create from template**.
1. Select the **Instance** or **Group** tab.
   - On the **Group** tab, if you are not in a group context and no group is pre-selected,
     a group dropdown list is displayed. Select a group to load its templates.
1. From the list of templates:
   - To preview the template, select **Preview**.
   - To use a template, select **Use template**.
1. Enter the project details:
   - **Project name**: Enter the name of your project.
   - **Project slug**: Enter the path to your project. GitLab uses the slug as the URL path.
   - **Project description (optional)** Enter a description for your project. The character limit is 500.
   - **Visibility Level**: Select the appropriate visibility level.
     See the [viewing and access rights](../public_access.md) for users.
1. Select **Create project**.
