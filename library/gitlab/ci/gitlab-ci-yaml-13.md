---
title: "CI/CD YAML syntax reference: spec (cont. 4)"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/yaml
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use CI/CD YAML syntax reference: spec (cont. 4)."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-yaml.md
  - by-subject/gitlab/ci/gitlab-ci-yaml-12.md
  - by-subject/gitlab/ci/gitlab-ci-yaml-14.md
---

# CI/CD YAML syntax reference

> Source: https://docs.gitlab.com/ci/yaml · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CI/CD YAML syntax reference: spec (cont. 4).

## spec (cont. 4)

- [Define conditional input options with spec:inputs:rules](by-subject/gitlab/ci/gitlab-ci-inputs.md).

##### spec:inputs:type

By default, inputs expect strings. Use spec:inputs:type to set a different required
type for inputs.

Keyword type: Header keyword. spec must be declared at the top of the configuration file,
in a header section.

Supported values: Can be one of:

- array, to accept an [array](by-subject/gitlab/ci/gitlab-ci-inputs.md) of inputs.
- string, to accept string inputs (default when not defined).
- number, to only accept numeric inputs.
- boolean, to only accept true or false inputs.

Example of spec:inputs:type:

```yaml
spec:
  inputs:
    job_name:
    website:
      type: string
    port:
      type: number
    available:
      type: boolean
    array_input:
      type: array
---
# The pipeline configuration would follow...
```

#### spec:include

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/206931) in GitLab 18.6 [with a feature flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named ci_file_inputs. Disabled by default.
- [Generally available](https://gitlab.com/gitlab-org/gitlab/-/issues/579240) in GitLab 18.9. Feature flag ci_file_inputs removed.
- [Changed](https://gitlab.com/gitlab-org/gitlab/-/issues/590532) in GitLab 19.4 [with a feature flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named ci_spec_include_own_context. Disabled by default.
- [Enabled on GitLab.com](https://gitlab.com/gitlab-org/gitlab/-/issues/624232) in GitLab 19.4.
- [Enabled on GitLab Self-Managed and GitLab Dedicated](https://gitlab.com/gitlab-org/gitlab/-/issues/624232) in GitLab 19.7.

Use spec:include to include external input definitions from other files.
You can share and reuse input definitions across multiple pipeline configurations.

Keyword type: Header keyword. spec must be declared at the top of the configuration file,
in a header section.

## spec (cont. 5)

Supported values: An array of include locations. Supports local, remote, and project includes only.

Example of spec:include:

```yaml
spec:
  include:
    - local: /shared-inputs.yml
  inputs:
    environment:
      default: production
---

deploy:
  script: echo "Deploying to $[[ inputs.environment ]]"
```

With multiple includes from different sources:

```yaml
spec:
  include:
    - local: /base-inputs.yml
    - remote: 'https://example.com/ci/common-inputs.yml'
    - project: 'my-group/shared-configs'
      ref: main
      file: '/ci/team-inputs.yml'
  inputs:
    environment:
      default: production
---

deploy:
  script: echo "Deploying to $[[ inputs.environment ]]"
```

Additional details:

- You cannot use spec:include in [CI/CD components](by-subject/gitlab/ci/gitlab-ci-components.md).
- External input files must contain only the inputs key. Other keys cause validation errors.
- External inputs are merged first, then inline inputs are applied.
- Inline inputs cannot have the same name as included inputs.
- When you include multiple input files, they are merged in the order specified.
- Supports local, remote, and project include types.
  Does not support template, component, or artifact includes.
- Include locations resolve against the repository and ref of the file that contains the spec section,
  not the file that included it.
  A local location is local to the file that declares spec:include.
- You cannot use a local location in a file added with include:remote or
  include:template, because those files have no repository to resolve against.
  Use include:project instead.

Related topics:

- [Use inputs from external files](by-subject/gitlab/ci/gitlab-ci-inputs.md).

#### spec:component
