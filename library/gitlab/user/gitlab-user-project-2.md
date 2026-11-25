---
title: "Create a project: Create a project from the HIPAA Audit Protocol template"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Create a project: Create a project from the HIPAA Audit Protocol template."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project.md
  - by-subject/gitlab/user/gitlab-user-project-3.md
---

# Create a project

> Source: https://docs.gitlab.com/user/project · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-11-25 · Task: Use Create a project: Create a project from the HIPAA Audit Protocol template.

## Create a project from the HIPAA Audit Protocol template

The HIPAA Audit Protocol template contains issues for audit inquiries in the
HIPAA Audit Protocol published by the U.S Department of Health and Human Services.

To create a project from the HIPAA Audit Protocol template:

1. In the upper-right corner, select Create new and New project/repository.
1. Select Create from template.
1. Select the Built-in tab.
1. Locate the HIPAA Audit Protocol template:
   - To preview the template, select Preview.
   - To use the template, select Use template.
1. Enter the project details:
   - Project name: Enter the name of your project.
   - Project slug: Enter the path to your project. GitLab uses the slug as the URL path.
   - Project description (optional) Enter a description for your project.
     The character limit is 500.
   - Visibility Level: Select the appropriate visibility level.
     See the [viewing and access rights](by-subject/gitlab/user/gitlab-user-public-access.md) for users.
1. Select Create project.

## Create a project from a custom template

- Group selector for browsing group templates outside a group context [introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/590012)
  in GitLab 18.11 [with a feature flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named constrain_group_project_templates. Disabled by default.
- Group selector for browsing group templates outside a group context [generally available](https://gitlab.com/gitlab-org/gitlab/-/issues/586332) in GitLab 19.0. Feature flag constrain_group_project_templates removed.

Custom project templates are available for your [instance](https://docs.gitlab.com/administration/project_templates.md)
and [group](https://docs.gitlab.com/group/custom_project_templates.md).

To create a project from a custom template:

1. In the upper-right corner, select Create new and New project/repository.
1. Select Create from template.
1. Select the Instance or Group tab.
   - On the Group tab, if you are not in a group context and no group is pre-selected,
     a group dropdown list is displayed. Select a group to load its templates.
1. From the list of templates:
   - To preview the template, select Preview.
   - To use a template, select Use template.
1. Enter the project details:
   - Project name: Enter the name of your project.
   - Project slug: Enter the path to your project. GitLab uses the slug as the URL path.
   - Project description (optional) Enter a description for your project. The character limit is 500.
   - Visibility Level: Select the appropriate visibility level.
     See the [viewing and access rights](by-subject/gitlab/user/gitlab-user-public-access.md) for users.
1. Select Create project.

## Create a project that uses SHA-256 hashing

- Status: Experiment

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/431864) in GitLab 16.7 [with a feature flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named support_sha256_repositories. Disabled by default. This feature is an [experiment](https://docs.gitlab.com/policy/development_stages_support.md#experiment).

> [!flag]
> The availability of this feature is controlled by a feature flag.
> For more information, see the history.
> This feature is available for testing, but not ready for production use.

You can select SHA-256 hashing for a project only when you create the project.
Git does not support migrating to SHA-256 later, or migrating back to SHA-1.

To create a project that uses SHA-256 hashing:

1. In the upper-right corner, select Create new and New project/repository.
1. Enter the project details:
   - Project name: Enter the name of your project.
   - Project slug: Enter the path to your project. GitLab uses the slug as the URL path.
   - Project description (optional) Enter a description for your project. The character limit is 500.
   - Visibility Level: Select the appropriate visibility level.
     See the [viewing and access rights](by-subject/gitlab/user/gitlab-user-public-access.md) for users.
1. In the Project Configuration area, expand the Experimental settings.
1. Select Use SHA-256 as the repository hashing algorithm.
1. Select Create project.
