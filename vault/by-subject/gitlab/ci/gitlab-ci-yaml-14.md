---
title: "CI/CD YAML syntax reference: `spec` (cont. 6)"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/yaml
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use CI/CD YAML syntax reference: `spec` (cont. 6)."
relates_to: ["gitlab-ci-yaml", "gitlab-ci-yaml-13", "gitlab-ci-yaml-15"]
---

# CI/CD YAML syntax reference

> Source: https://docs.gitlab.com/ci/yaml · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use CI/CD YAML syntax reference: `spec` (cont. 6).

## `spec` (cont. 6)

- You cannot use `spec:include` in [CI/CD components](../components/_index.md#component-spec-section).
- External input files must contain only the `inputs` key. Other keys cause validation errors.
- External inputs are merged first, then inline inputs are applied.
- Inline inputs cannot have the same name as included inputs.
- When you include multiple input files, they are merged in the order specified.
- Supports [`local`](#includelocal), [`remote`](#includeremote), and [`project`](#includeproject) include types.
  Does not support `template`, `component`, or `artifact` includes.
- Include locations resolve against the repository and ref of the file that contains the `spec` section,
  not the file that included it.
  A `local` location is local to the file that declares `spec:include`.
- You cannot use a `local` location in a file added with [`include:remote`](#includeremote) or
  [`include:template`](#includetemplate), because those files have no repository to resolve against.
  Use [`include:project`](#includeproject) instead.

**Related topics**:

- [Use inputs from external files](../inputs/_index.md#define-pipeline-inputs-in-external-files).

---

#### `spec:component`

{{< history >}}

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/438275) in GitLab 18.6 as a [beta](../../policy/development_stages_support.md#beta) [with a feature flag](../../administration/feature_flags/_index.md) named `ci_component_context_interpolation`. Enabled by default.
- [Generally available](https://gitlab.com/gitlab-org/gitlab/-/issues/571986) in GitLab 18.7. Feature flag `ci_component_context_interpolation` removed.

{{< /history >}}

Use `spec:component` to define which component context data is available for interpolation
in a [CI/CD component](../components/_index.md).

Component context provides metadata about the component itself, such as its name, version,
and the commit SHA. This allows component templates to reference their own metadata dynamically.

## `spec` (cont. 7)

Use the interpolation format `$[[ component.field-name ]]` to reference component context
values in the component template.

**Keyword type**: Header keyword. `spec` must be declared at the top of the configuration file,
in a header section.

**Supported values**: An array of strings. Each string must be one of:

- `name`: The component name as specified in the component path.
- `sha`: The commit SHA of the component.
- `version`: The resolved semantic version from the catalog resource. Returns `null` if:
  - The component is not a catalog resource.
  - The reference is a branch name or commit SHA (not a released version).
- `reference`: The original reference specified after `@` in the component path.
  For example, `1.0`, `~latest`, a branch name, or a commit SHA.

**Example of `spec:component`**:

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

**Additional details**:

- The `version` field resolves to the actual semantic version when using:
  - A full version like `@1.0.0` (returns `1.0.0`)
  - A partial version like `@1.0` (returns the latest matching version, for example `1.0.2`)
  - `@~latest` (returns the latest version)
- The `reference` field always returns the exact value specified after `@`:
  - `@1.0` returns `1.0` (while `version` might return `1.0.2`)
  - `@~latest` returns `~latest` (while `version` returns the actual version number)
  - `@abc123` returns `abc123` (while `version` returns `null`)

**Related topics**:

- [Use component context in components](../components/_index.md#use-component-context-in-components).

---

#### `spec:description`

{{< history >}}
