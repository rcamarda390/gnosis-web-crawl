---
title: "CI/CD YAML syntax reference: spec (cont. 6)"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/yaml
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use CI/CD YAML syntax reference: spec (cont. 6)."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-yaml.md
  - by-subject/gitlab/ci/gitlab-ci-yaml-13.md
  - by-subject/gitlab/ci/gitlab-ci-yaml-15.md
---

# CI/CD YAML syntax reference

> Source: https://docs.gitlab.com/ci/yaml · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CI/CD YAML syntax reference: spec (cont. 6).

## spec (cont. 6)

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/438275) in GitLab 18.6 as a [beta](https://docs.gitlab.com/policy/development_stages_support.md#beta) [with a feature flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named ci_component_context_interpolation. Enabled by default.
- [Generally available](https://gitlab.com/gitlab-org/gitlab/-/issues/571986) in GitLab 18.7. Feature flag ci_component_context_interpolation removed.

Use spec:component to define which component context data is available for interpolation
in a [CI/CD component](by-subject/gitlab/ci/gitlab-ci-components.md).

Component context provides metadata about the component itself, such as its name, version,
and the commit SHA. This allows component templates to reference their own metadata dynamically.

Use the interpolation format `$[[ component.field-name ]]` to reference component context
values in the component template.

Keyword type: Header keyword. spec must be declared at the top of the configuration file,
in a header section.

Supported values: An array of strings. Each string must be one of:

- name: The component name as specified in the component path.
- sha: The commit SHA of the component.
- version: The resolved semantic version from the catalog resource. Returns null if:
  - The component is not a catalog resource.
  - The reference is a branch name or commit SHA (not a released version).
- reference: The original reference specified after @ in the component path.
  For example, 1.0, ~latest, a branch name, or a commit SHA.

Example of spec:component:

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

Additional details:

## spec (cont. 7)

- The version field resolves to the actual semantic version when using:
  - A full version like @1.0.0 (returns 1.0.0)
  - A partial version like @1.0 (returns the latest matching version, for example 1.0.2)
  - @~latest (returns the latest version)
- The reference field always returns the exact value specified after @:
  - @1.0 returns 1.0 (while version might return 1.0.2)
  - @~latest returns ~latest (while version returns the actual version number)
  - @abc123 returns abc123 (while version returns null)

Related topics:

- [Use component context in components](by-subject/gitlab/ci/gitlab-ci-components.md).

#### spec:description

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/588286) in GitLab 18.10.

Use spec:description to provide a short description of the component. The description
is displayed in the CI/CD Catalog on the component details page, above the inputs table.

Keyword type: Header keyword. spec must be declared at the top of the configuration file,
in a header section.

Supported values: A string describing the component.

Example of spec:description:

```yaml
spec:
  description: "A description of the component visible to users in the CI/CD Catalog."
  inputs:
    stage:
      default: test
---
scan-job:
  stage: $[[ inputs.stage ]]
  script: ./run-scan.sh
```

## Job keywords

The following topics explain how to use keywords to configure CI/CD pipelines.
