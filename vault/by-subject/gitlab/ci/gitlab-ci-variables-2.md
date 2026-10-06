---
title: "CI/CD variables: Define a CI/CD variable in the UI"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/variables
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use CI/CD variables: Define a CI/CD variable in the UI."
relates_to: ["gitlab-ci-variables", "gitlab-ci-variables-3"]
---

# CI/CD variables

> Source: https://docs.gitlab.com/ci/variables · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use CI/CD variables: Define a CI/CD variable in the UI.

## Define a CI/CD variable in the UI

Sensitive variables like tokens or passwords should be stored in the settings in the UI,
not in the `.gitlab-ci.yml` file.

By default, pipelines from forked projects can't access the CI/CD variables available to the parent project.
If you [run a merge request pipeline in the parent project for a merge request from a fork](../pipelines/merge_request_pipelines.md#run-pipelines-in-the-parent-project),
all variables become available to the pipeline.

## For a project

{{< history >}}

- Default visibility [changed](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/195494) from **Visible** to **Masked** in GitLab 18.3.

{{< /history >}}

You can add CI/CD variables to a project's settings. Projects can have a maximum of 8000 CI/CD variables.

Prerequisites:

- You must be a project member with the Maintainer role.

To add or update variables in the project settings:

1. In the top bar, select **Search or go to** and find your project.
1. In the left sidebar, select **Settings** > **CI/CD**.
1. Expand **Variables**.
1. Select **Add variable** and fill in the details:
   - **Key**: Must be one line, with no spaces, using only letters, numbers, or `_`.
   - **Value**: The value is limited to 10,000 characters, but also bounded by any limits in the
     runner's operating system. The value has extra limitations if **Visibility** is set to **Masked**
     or **Masked and hidden**.
   - **Type**: `Variable` (default) or [`File`](#use-file-type-cicd-variables).
   - **Environment scope**: Optional. **All (default)** (`*`), a specific [environment](../environments/_index.md),
     or a wildcard environment scope.
   - **Protect variable** Optional. If selected, the variable is only available in pipelines
     that run on protected branches or protected tags.
   - **Visibility**: Select **Visible**, **Masked** (default), or **Masked and hidden**.
   - **Expand variable reference**: Optional. If selected, the variable can reference another variable.
     It is not possible to reference another variable if **Visibility** is set to **Masked** or **Masked and hidden**.

Alternatively, project variables can be added [by using the API](../../api/project_level_variables.md).

## For a group

{{< history >}}

- Default visibility [changed](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/195494) from **Visible** to **Masked** in GitLab 18.3.

{{< /history >}}

You can make a CI/CD variable available to all projects in a group. Groups can have a maximum of 30000 CI/CD variables.

Prerequisites:

- You must be a group member with the Owner role.

To add a group variable:

1. In the top bar, select **Search or go to** and find your group.
1. In the left sidebar, select **Settings** > **CI/CD**.
1. Expand **Variables**.
1. Select **Add variable** and fill in the details:
   - **Key**: Must be one line, with no spaces, using only letters, numbers, or `_`.
   - **Value**: The value is limited to 10,000 characters, but also bounded by any limits in the
     runner's operating system. The value has extra limitations if **Visibility** is set to **Masked**
     or **Masked and hidden**.
   - **Type**: `Variable` (default) or [`File`](#use-file-type-cicd-variables).
   - **Protect variable** Optional. If selected, the variable is only available in pipelines
     that run on protected branches or protected tags.
   - **Visibility**: Select **Visible**, **Masked** (default), **Masked and hidden**.
   - **Expand variable reference**: Optional. If selected, the variable can reference another variable.
     It is not possible to reference another variable if **Visibility** is set to **Masked** or **Masked and hidden**.

The group variables that are available in a project are listed in the project's
**Settings** > **CI/CD** > **Variables** section. Variables from subgroups are recursively inherited.

Alternatively, group variables can be added [by using the API](../../api/group_level_variables.md).

#### Environment scope

{{< details >}}

- Tier: Premium, Ultimate

{{< /details >}}

To set a group CI/CD variable to only be available for certain environments:
