---
title: "Description templates: Set instance-level description templates"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/description_templates
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Description templates: Set instance-level description templates."
relates_to: ["gitlab-user-project-description-templates", "gitlab-user-project-description-templates-3", "gitlab-user-project-description-templates-5"]
---

# Description templates

> Source: https://docs.gitlab.com/user/project/description_templates · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Description templates: Set instance-level description templates.

## Set instance-level description templates

{{< details >}}

- Tier: Premium, Ultimate
- Offering: GitLab Self-Managed, GitLab Dedicated

{{< /details >}}

For issues and merge requests, you can set a description template for an entire instance
by using an [instance template repository](../../administration/settings/instance_template_repository.md).
You can also use the instance template repository for file templates.

You might also be interested in [project templates](../../administration/project_templates.md)
that you can use when creating a new project in the instance.

## Set group-level description templates

{{< details >}}

- Tier: Premium, Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

{{< /details >}}

With description templates for a group, you can select a project in the group to store
your templates. Then, you can access these templates in other projects in the group.
As a result, you can use the same templates in issues and merge requests in all the group's projects.

Prerequisites:

- You must have the Owner role for the group.
- The project must be a direct child of the group.

To re-use templates [you've created](#create-a-description-template):

1. In the top bar, select **Search or go to** and find your group.
1. In the left sidebar, select **Settings** > **General**.
1. Expand **Templates**.
1. From the dropdown list, select your template project as the template repository for the group.
1. Select **Save changes**.

![Group template settings.](img/group_file_template_settings_v11_5.png)

You might also be interested in templates for various
[file types in groups](../group/manage.md#group-file-templates).

## Set a default template for merge requests and issues

In a project, you can choose a default description template for new issues and merge requests.
As a result, every time a new merge request or issue is created, it's pre-filled with the text you
entered in the template.

Prerequisites:

- On your project's left sidebar, select **Settings** > **General** and expand **Visibility, project features, permissions**.
  Ensure issues or merge requests are set to either **Everyone with access** or **Only Project Members**.

To set a default description template for merge requests, either:

- [Create a merge request template](#create-a-merge-request-template) named `Default.md` (case-insensitive)
  and save it in `.gitlab/merge_request_templates/`.
  The `Default.md` template does not take priority over the default template set in project settings.
  For more information, see [priority of default description templates](#priority-of-default-description-templates).
- Users on GitLab Premium and Ultimate: set the default template in project settings:

  1. In the top bar, select **Search or go to** and find your project.
  1. Select **Settings** > **Merge requests**.
  1. In the **Default description template for merge requests** section, fill in the text area.
  1. Select **Save changes**.

To set a default description for work items, either:

- [Create a description template](#create-a-description-template) named `Default.md` (case-insensitive)
  and save it in `.gitlab/issue_templates/`.
  The `Default.md` template does not take priority over the default description set in project settings.
  For more information, see [priority of default description templates](#priority-of-default-description-templates).
- Users on GitLab Premium and Ultimate: set the default template in project settings:

  1. In the top bar, select **Search or go to** and find your project.
  1. Select **Settings** > **General**.
  1. Expand **Default description for work items**.
  1. Fill in the text area.
  1. Select **Save changes**.
