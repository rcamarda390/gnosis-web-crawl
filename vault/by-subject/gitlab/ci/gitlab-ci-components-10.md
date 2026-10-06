---
title: "CI/CD components: View component usage details"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/components
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use CI/CD components: View component usage details."
relates_to: ["gitlab-ci-components", "gitlab-ci-components-9", "gitlab-ci-components-11"]
---

# CI/CD components

> Source: https://docs.gitlab.com/ci/components · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use CI/CD components: View component usage details.

## View component usage details

{{< details >}}

- Tier: Premium, Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

{{< /details >}}

{{< history >}}

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/work_items/579460) in GitLab 19.0.

{{< /history >}}

If you maintain CI/CD catalog component projects, you can view detailed component usage information to understand which projects use the components and which versions they use.
This helps you plan upgrades, communicate deprecations, and identify projects that use outdated versions.

The detail page also displays a usage count next to each component name.
This count is version-specific and shows the number of unique projects that
used that component version in the last 30 days.

Prerequisites:

- You must have the Maintainer or Owner role for the catalog resource project.

To view component usage details:

1. In the top bar, select **Search or go to** > **Explore**.
1. Select **CI/CD Catalog**.
1. Select a component project from the catalog.
1. On the detail page, select the **Usage** tab.

This tab lists the projects that included any of this project's component in a pipeline in the last 30 days.
The list only includes projects that you have permission to view.

The details include:

- **Project path**: The full path of the project, with a link to the project.
- **Status**: If the project used the latest version of the component, it is labeled as **Up to date**. Otherwise, it is **Outdated**.
- **Components used**: The names and versions of the components used by the project.

Projects not visible to you are displayed as **Private project** without a link.

You can use this information to:

- Identify projects that use outdated component versions and need to upgrade.
- Notify project maintainers when a new version is available or when deprecating a component.
- Understand the adoption of specific component versions across your organization.

## Publish a component project

To publish a component project in the CI/CD catalog, you must:

1. Set the project as a catalog project.
1. Publish a new release.

#### Set a component project as a catalog project

To make published versions of a component project visible in the CI/CD catalog,
you must set the project as a catalog project.

Prerequisites:

- You must have the Owner role for the project.

To set the project as a catalog project:

1. In the top bar, select **Search or go to** and find your project.
1. In the left sidebar, select **Settings** > **General**.
1. Expand **Visibility, project features, permissions**.
1. Turn on the **CI/CD Catalog project** toggle.

The project only becomes findable in the catalog after you publish a new release.

To use automation to enable this setting, you can use the [`mutationcatalogresourcescreate`](../../api/graphql/reference/_index.md#mutationcatalogresourcescreate)
GraphQL endpoint. [Issue 463043](https://gitlab.com/gitlab-org/gitlab/-/issues/463043)
proposes to expose this in the REST API as well.

#### Publish a new release

CI/CD components can be [used](#use-a-component) without being listed in the CI/CD catalog.
However, publishing a component's releases in the catalog makes it discoverable to other users.

Prerequisites:

- You must have the Maintainer or Owner role for the project.
- The project must:
  - Be set as a [catalog project](#set-a-component-project-as-a-catalog-project).
  - Have a [project description](../../user/project/working_with_projects.md#edit-a-project) defined.
  - Have a `README.md` file in the root directory for the commit SHA of the tag being released.
  - Have at least one [CI/CD component in the `templates/` directory](#directory-structure)
    for the commit SHA of the tag being released.
- You must use the [`release` keyword](../yaml/_index.md#release) in a CI/CD job to create the release,
  not the [Releases API](../../api/releases/_index.md#create-a-release).
