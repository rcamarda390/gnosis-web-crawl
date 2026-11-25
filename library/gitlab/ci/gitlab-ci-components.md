---
title: "CI/CD components"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/components
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use CI/CD components."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-components-2.md
---

# CI/CD components

> Source: https://docs.gitlab.com/ci/components · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CI/CD components.

- Tier: Free, Premium, Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

- [Generally available](https://gitlab.com/gitlab-com/www-gitlab-com/-/merge_requests/134062) in GitLab 17.0.

A CI/CD component is a reusable single pipeline configuration unit. Use components
to create a small part of a larger pipeline, or even to compose a complete pipeline configuration.

A component can be configured with [input parameters](by-subject/gitlab/ci/gitlab-ci-inputs.md) for more
dynamic behavior.

CI/CD components are similar to the other kinds of [configuration added with the include keyword](https://docs.gitlab.com/yaml/includes.md),
but have several advantages:

- Components can be listed in the CI/CD Catalog.
- Components can be released and used with a specific version.
- Multiple components can be defined in the same project and versioned together.

Instead of creating your own components, you can also search for published components
that have the functionality you need in the CI/CD Catalog.

<i class="fa-youtube-play" aria-hidden="true"></i>
For an introduction and hands-on examples, see [Efficient DevSecOps workflows with reusable CI/CD components](https://www.youtube.com/watch?v=-yvfSFKAgbA).

For common questions and additional support, see the [FAQ: GitLab CI/CD Catalog](https://about.gitlab.com/blog/faq-gitlab-ci-cd-catalog/)
blog post.

## Component project

- The maximum number of components per project [changed](https://gitlab.com/gitlab-org/gitlab/-/issues/569158) from 30 to 100 in GitLab 18.5.

A component project is a GitLab project with a repository that hosts one or more components.
All components in the project are versioned together, with a maximum of 100 components per project.

If a component requires different versioning from other components, the component should be moved
to a dedicated component project.

## Create a component project

To create a component project, you must:

1. [Create a new project](by-subject/gitlab/user/gitlab-user-project.md) with a README.md file:
   - Ensure the description gives a clear introduction to the component.
   - Optional. After the project is created, you can [add a project avatar](by-subject/gitlab/user/gitlab-user-project-working-with-projects.md).

   Components published to the CI/CD catalog use both the description and avatar when displaying the component project's summary.

1. Add a YAML configuration file for each component, following the required directory structure.
   For example:

   ```yaml
   spec:
     inputs:
       stage:
         default: test
   ---
   component-job:
     script: echo job 1
     stage: $[[ inputs.stage ]]
   ```

You can use the component immediately, but you might want to consider
publishing the component to the CI/CD catalog.
