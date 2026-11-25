---
title: "CI/CD components: Use a component (cont. 1)"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/components
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use CI/CD components: Use a component (cont. 1)."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-components.md
  - by-subject/gitlab/ci/gitlab-ci-components-2.md
  - by-subject/gitlab/ci/gitlab-ci-components-4.md
---

# CI/CD components

> Source: https://docs.gitlab.com/ci/components · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CI/CD components: Use a component (cont. 1).

## Use a component (cont. 1)

For example, two jobs with the same name would merge together into a single job.
Similarly, a component using extends for configuration with the same name as a job in your pipeline
could extend the wrong configuration. Make sure your pipeline and the component do not share
any configuration with the same name, unless you intend to [override](https://docs.gitlab.com/yaml/includes.md#override-included-configuration-values)
the component's configuration.

To use GitLab.com components on a GitLab Self-Managed instance, you must
mirror the component project.

> [!warning]
> If a component requires the use of tokens, passwords, or other sensitive data to function,
> be sure to audit the component's source code to verify that the data is only used to
> perform actions that you expect and authorize. You should also use tokens and secrets
> with the minimum permissions, access, or scope required to complete the action.

## Component versions

In order of highest priority first, the component version can be:

- A commit SHA, for example e3262fdd0914fa823210cdb79a8c421e2cef79d8.
- A tag, for example: 1.0.0. If a tag and commit SHA exist with the same name,
  the commit SHA takes precedence over the tag. Components released to the CI/CD Catalog
  must be tagged with a semantic version.
- A branch name, for example main. If a branch and tag exist with the same name,
  the tag takes precedence over the branch.
- ~latest or a partial semantic version, which selects the latest version in the specified pattern
  published in the CI/CD Catalog. Use ~latest only if you want to use the absolute
  latest version at all times, which could include breaking changes. ~latest
  does not include pre-releases, for example 1.0.1-rc, which are not considered
  production-ready.

You can use any version supported by the component, but using a version published
to the CI/CD catalog is recommended. The version referenced with a commit SHA or branch name
might not be published in the CI/CD catalog, but could be used for testing.

#### Partial semantic versions

When you reference a CI/CD catalog component, use partial semantic version numbers or ~latest
to select the latest published version that matches your specification.
These formats only work with published CI/CD catalog components, not with regular project components.

This approach offers significant benefits for both consumers and authors of components:

## Component versions (cont. 1)

- For users, using partial versions is an excellent way to automatically receive
  minor or patch updates without risking breaking changes from major releases. This ensures
  your pipelines stay up-to-date with the latest bug fixes and security patches
  while maintaining stability.
- For component authors, partial version support allows major version releases
  without risk of immediately breaking existing pipelines. Users who have
  specified partial versions continue to use the latest compatible minor or patch version,
  giving them time to update their pipelines at their own pace.

Use:

- 1.2 to select the latest 1.2.* version
- 1 to select the latest 1.*.* version
- ~latest to select the latest released version

For example, a component has versions: 1.0.0, 1.1.0, 1.1.1, 1.2.0, 2.0.0, 2.0.1, 2.1.0

When referencing the component:

- 1 selects 1.2.0
- 1.1 selects 1.1.1
- ~latest selects 2.1.0

Pre-release versions are never fetched when using partial version selection. To fetch
a pre-release version, specify the full version, for example 1.0.1-rc.
