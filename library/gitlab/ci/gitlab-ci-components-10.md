---
title: "CI/CD components: Publish a component project (cont. 1)"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/components
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use CI/CD components: Publish a component project (cont. 1)."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-components.md
  - by-subject/gitlab/ci/gitlab-ci-components-9.md
  - by-subject/gitlab/ci/gitlab-ci-components-11.md
---

# CI/CD components

> Source: https://docs.gitlab.com/ci/components · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CI/CD components: Publish a component project (cont. 1).

## Publish a component project (cont. 1)

1. Add a job to the project's .gitlab-ci.yml file that uses the release
   keyword to create the new release when a tag is created.
   You should configure the tag pipeline to test the components before
   running the release job. For example:

   ```yaml
   create-release:
     stage: release
     image: registry.gitlab.com/gitlab-org/cli:latest
     script: echo "Creating release $CI_COMMIT_TAG"
     rules:
       - if: $CI_COMMIT_TAG
     release:
       tag_name: $CI_COMMIT_TAG
       description: "Release $CI_COMMIT_TAG of components in $CI_PROJECT_PATH"
   ```

1. Create a [new tag](https://docs.gitlab.com/user/project/repository/tags/_index.md#create-a-tag) for the release,
   which should trigger a tag pipeline that contains the job responsible for creating the release.
   The tag must use semantic versioning.

After the release job completes successfully, the release is created and the new version
is published to the CI/CD catalog.

#### Semantic versioning

When tagging and releasing new versions of components to the Catalog,
you must use [semantic versioning](https://semver.org). Semantic versioning is the standard
for communicating that a change is a major, minor, patch, or other kind of change.

For example, 1.0.0, 2.3.4, and 1.0.0-alpha are all valid semantic versions.

## Unpublish a component project

To remove a component project from the catalog, turn off the CI/CD Catalog resource
toggle in the project settings.

> [!warning]
> This action destroys the metadata about the component project and its versions published
> in the catalog. The project and its repository still exist, but are not visible in the catalog.

To publish the component project in the catalog again, you need to publish a new release.

## Verified component creators

- [Introduced for GitLab.com](https://gitlab.com/gitlab-org/gitlab/-/issues/433443) in GitLab 16.11
- [Introduced for GitLab Self-Managed and GitLab Dedicated](https://gitlab.com/gitlab-org/gitlab/-/issues/460125) in GitLab 18.1

Some CI/CD components display a verified icon. The icon indicates the component was created
and is maintained by users verified by GitLab or the instance administrator:

- GitLab-maintained : GitLab.com components that are created and maintained by GitLab.
- GitLab Partner : GitLab.com components that are independently created
  and maintained by a GitLab-verified partner.

  GitLab partners can contact a member of the GitLab Partner Alliance to have their
  namespace on GitLab.com flagged as GitLab-verified. Then any CI/CD components located in the
  namespace are badged as GitLab Partner components. The Partner Alliance member
  creates an [internal request issue (GitLab team members only)](https://gitlab.com/gitlab-com/support/internal-requests/-/issues/new?description_template=CI%20Catalog%20Badge%20Request)
  on behalf of the verified partner.

  > [!warning]
  > GitLab Partner-created components are provided as-is, without warranty of any kind.
  > An end user's use of a GitLab Partner-created component is at their own risk and
  > GitLab shall have no indemnification obligations nor any liability of any type
  > with respect to the end user's use of the component. The end user's use of such content
  > and any liability related thereto shall be between the publisher of the content and the end user.

- Verified creator : Components created and maintained by
  a user verified by an administrator.

#### Set a component as maintained by a verified creator

- Tier: Free, Premium, Ultimate
- Offering: GitLab Self-Managed, GitLab Dedicated

- [Introduced for GitLab Self-Managed and GitLab Dedicated](https://gitlab.com/gitlab-org/gitlab/-/issues/460125) in GitLab 18.1
