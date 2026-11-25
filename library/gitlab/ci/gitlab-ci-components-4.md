---
title: "CI/CD components: Use component context in components"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/components
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use CI/CD components: Use component context in components."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-components.md
  - by-subject/gitlab/ci/gitlab-ci-components-3.md
  - by-subject/gitlab/ci/gitlab-ci-components-5.md
---

# CI/CD components

> Source: https://docs.gitlab.com/ci/components · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CI/CD components: Use component context in components.

## Use component context in components

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/438275) in GitLab 18.6 as a [beta](https://docs.gitlab.com/policy/development_stages_support.md#beta) [with a feature flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named ci_component_context_interpolation. Enabled by default.
- [Generally available](https://gitlab.com/gitlab-org/gitlab/-/issues/571986) in GitLab 18.7. Feature flag ci_component_context_interpolation removed.

Components can access metadata about themselves with a component context [CI/CD expression](https://docs.gitlab.com/yaml/expressions.md).
Use this expression in component templates to reference the version, commit SHA, and other
metadata dynamically.

To use component context in a component, you must:

1. Declare which component context fields the component needs in the [spec:component](by-subject/gitlab/ci/gitlab-ci-yaml.md) header.
   spec:component supports name, sha, version, and reference fields.
1. Reference the context fields using the CI/CD expression `$[[ component.field-name ]]` in the component template (outside the spec section).

For example, a component that references a Docker image built with the same version:

```yaml
spec:
  component: [name, version, reference]
  inputs:
    stage:
      default: build
---

build-image:
  stage: $[[ inputs.stage ]]
  image: registry.example.com/$[[ component.name ]]:$[[ component.version ]]
  script:
    - echo "Building with component version $[[ component.version ]]"
    - echo "Component reference: $[[ component.reference ]]"
```

You can also use component context to [reference versioned resources](https://docs.gitlab.com/ci/examples.md#use-component-context-to-reference-versioned-resources).

## Component spec section

The spec section in a component template defines the component's configuration and inputs.
You can use the following keywords in the spec section:

- [description](by-subject/gitlab/ci/gitlab-ci-yaml.md): Provide a short description of the component that is displayed in the CI/CD Catalog.
- [inputs](by-subject/gitlab/ci/gitlab-ci-yaml.md): Define input parameters for users to customize component configuration.
- [component](by-subject/gitlab/ci/gitlab-ci-yaml.md): Declare which component context fields to make available for interpolation (like name, sha, version, and reference).

> [!note]
> You cannot use [spec:include](by-subject/gitlab/ci/gitlab-ci-yaml.md) in components.
> Components should be self-contained and not depend on external files. Define inputs
> directly in the component instead of including them from separate files.

## Write a component

This section describes some best practices for creating high quality component projects.

## Manage dependencies

While it's possible for a component to use other components in turn, make sure to carefully select the dependencies. To manage dependencies, you should:

- Keep dependencies to a minimum. A small amount of duplication is usually better than having dependencies.
- Rely on local dependencies whenever possible. For example, using [include:local](by-subject/gitlab/ci/gitlab-ci-yaml.md) is a good way
  to ensure the same Git SHA is used across multiple files.
- When depending on components from other projects, pin their version to a release from the catalog rather than using moving target
  versions such as ~latest or a Git reference. Using a release or Git SHA guarantees that you are fetching the same revision
  all the time and that consumers of your component get consistent behavior.
- Update your dependencies regularly by pinning them to newer releases. Then publish a new release of your components with updated
  dependencies.
- Evaluate the permissions of dependencies, and use dependencies that require the least amount of permissions.
  For example, if you need to build an image, consider using [Buildah](https://buildah.io/) instead of Docker, so that you don't
  require a Runner with a privileged Docker daemon.
