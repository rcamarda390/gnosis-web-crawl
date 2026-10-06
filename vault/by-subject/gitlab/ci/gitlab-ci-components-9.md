---
title: "CI/CD components: CI/CD Catalog"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/components
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use CI/CD components: CI/CD Catalog."
relates_to: ["gitlab-ci-components", "gitlab-ci-components-8", "gitlab-ci-components-10"]
---

# CI/CD components

> Source: https://docs.gitlab.com/ci/components · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use CI/CD components: CI/CD Catalog.

## CI/CD Catalog

{{< details >}}

- Tier: Free, Premium, Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

{{< /details >}}

{{< history >}}

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/407249) as an [experiment](../../policy/development_stages_support.md#experiment) in GitLab 16.1.
- [Moved](https://gitlab.com/gitlab-org/gitlab/-/issues/432045) to [beta](../../policy/development_stages_support.md#beta) in GitLab 16.7.
- [Made generally available](https://gitlab.com/gitlab-org/gitlab/-/issues/454306) in GitLab 17.0.

{{< /history >}}

The [CI/CD Catalog](https://gitlab.com/explore/catalog) is a list of projects with published CI/CD components you can use
to extend your CI/CD workflow.

Anyone can [create a component project](#create-a-component-project) and add it to
the CI/CD Catalog, or contribute to an existing project to improve the available components.

For a click-through demo, see [the CI/CD Catalog beta Product Tour](https://gitlab.navattic.com/cicd-catalog).
<!-- Demo published on 2024-01-24 -->

## View the CI/CD Catalog

To access the CI/CD Catalog and view the published components that are available to you:

1. In the top bar, select **Search or go to**.
1. Select **Explore**.
1. Select **CI/CD Catalog**.

Alternatively, if you are already in the [pipeline editor](../pipeline_editor/_index.md)
in your project, you can select **CI/CD Catalog**.

Visibility of components in the CI/CD catalog follows the component source project's
[visibility setting](../../user/public_access.md). Components with source projects set to:

- Private are visible only to users assigned the Guest, Planner, Reporter, Developer, Maintainer, or Owner role for the source component project. To use a component, you must have the Reporter, Developer, Maintainer, or Owner role.
- Internal are visible only to users logged into the GitLab instance.
- Public are visible to anyone with access to the GitLab instance.

Each CI/CD Catalog project in the listing displays a usage count.
This count represents the total number of unique projects that used any component
from the Catalog project in a pipeline in the last 30 days.

## View CI/CD Catalog project analytics

{{< details >}}

- Tier: Free, Premium, Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

{{< /details >}}

{{< history >}}

- [Introduced](https://gitlab.com/groups/gitlab-org/-/epics/14027) in GitLab 18.9.

{{< /history >}}

If you maintain CI/CD catalog resources, you can view usage analytics to understand how your components are being adopted across projects.

Prerequisites:

- You must have the Maintainer or Owner role for one or more catalog resource projects.

To view catalog resource analytics:

1. In the top bar, select **Search or go to** > **Explore**.
1. Select **CI/CD Catalog**.
1. Select the **Analytics** tab.

The Analytics view displays the catalog resources where you have the Maintainer or Owner role.
This view shows:

- **Projects**: The catalog resource name and its latest released version.
- **Usage statistics**: The number of unique projects that used a component from this catalog resource in a pipeline in the last 30 days.
- **Components**: A list of components available in the latest version of the catalog resource.

For example:

![The catalog resource analytics page showing 3 components and their usage numbers.](img/catalog_analytics_v18_10.png)

You can use this information to:

- Identify which catalog resources are most widely adopted.
- Track usage trends for your components over time.
- Understand which projects are using your catalog resources.
- Make informed decisions about component maintenance and deprecation.
