---
title: "CI/CD components: Verified component creators (cont. 1)"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/components
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use CI/CD components: Verified component creators (cont. 1)."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-components.md
  - by-subject/gitlab/ci/gitlab-ci-components-10.md
  - by-subject/gitlab/ci/gitlab-ci-components-12.md
---

# CI/CD components

> Source: https://docs.gitlab.com/ci/components · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CI/CD components: Verified component creators (cont. 1).

## Verified component creators (cont. 1)

A GitLab administrator can set a CI/CD component as created and maintained by a verified creator:

1. Open GraphiQL in the instance with your administrator account, for example at: https://gitlab.example.com/-/graphql-explorer.
1. Run this query, replacing root-level-group with the root namespace of the component to verify:

   ```graphql
   mutation {
     verifiedNamespaceCreate(input: { namespacePath: "root-level-group",
       verificationLevel: VERIFIED_CREATOR_SELF_MANAGED
       }) {
       errors
     }
   }
   ```

After the query completes, all components in projects in the root namespace are verified.
The Verified creator badge displays next to the component names in the CI/CD catalog.

To remove the badge from a component, repeat the query with UNVERIFIED for verificationLevel.

## Convert a CI/CD template to a component

Any existing CI/CD template that you use in projects by using the include: syntax
can be converted to a CI/CD component:

1. Decide if you want the component to be grouped with other components as part of
   an existing component project, or create a new component project.
1. Create a YAML file in the component project according to the directory structure.
1. Copy the content of the original template YAML file into the new component YAML file.
1. Refactor the new component's configuration to:
   - Follow the guidance on writing a component.
   - Improve the configuration, for example by enabling [merge request pipelines](https://docs.gitlab.com/pipelines/merge_request_pipelines.md)
     or making it [more efficient](https://docs.gitlab.com/pipelines/pipeline_efficiency.md).
1. Leverage the .gitlab-ci.yml in the components repository to test changes to the component.
1. Tag and release the component.

You can learn more by following a practical example for [migrating the Go CI/CD template to CI/CD component](https://docs.gitlab.com/ci/examples.md#cicd-component-migration-example-go).

## Use a GitLab.com component on GitLab Self-Managed

- Tier: Premium, Ultimate
- Offering: GitLab Self-Managed, GitLab Dedicated

The CI/CD catalog of a fresh install of a GitLab instance starts with no published CI/CD components.
To populate your instance's catalog, you can:

- Publish your own components.
- Mirror components from GitLab.com in your GitLab Self-Managed instance.

To mirror a GitLab.com component in your GitLab Self-Managed instance:

1. Make sure that [network outbound requests](https://docs.gitlab.com/security/webhooks.md) are allowed for gitlab.com.
1. [Create a group](by-subject/gitlab/user/gitlab-user-group.md) to host the component projects (recommended group: components).
1. [Create a mirror of the component project](https://docs.gitlab.com/user/project/repository/mirror/pull.md) in the new group.
1. Write a [project description](by-subject/gitlab/user/gitlab-user-project-working-with-projects.md)
   for the component project mirror because mirroring repositories does not copy the description.
1. Set the self-hosted component project as a catalog resource.
1. Publish [a new release](by-subject/gitlab/user/gitlab-user-project-releases.md) in the self-hosted component project by
   [running a pipeline](by-subject/gitlab/ci/gitlab-ci-pipelines.md) for a tag (usually the latest tag).

## For component users

As anyone can publish components to the catalog, you should carefully review components before using them in your project.
Use of GitLab CI/CD components is at your own risk and GitLab cannot guarantee the security of third-party components.

When using third-party CI/CD components, consider the following security best practices:
