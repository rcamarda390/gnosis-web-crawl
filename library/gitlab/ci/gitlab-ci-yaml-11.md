---
title: "CI/CD YAML syntax reference: spec"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/yaml
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use CI/CD YAML syntax reference: spec."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-yaml.md
  - by-subject/gitlab/ci/gitlab-ci-yaml-10.md
  - by-subject/gitlab/ci/gitlab-ci-yaml-12.md
---

# CI/CD YAML syntax reference

> Source: https://docs.gitlab.com/ci/yaml · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CI/CD YAML syntax reference: spec.

## spec

Add a spec section to a YAML file's header to control how the pipeline that includes the file behaves.

Specs must be declared at the top of a configuration file, in a header section separated
from the rest of the configuration with ---.

#### spec:inputs

You can use spec:inputs to define [inputs](by-subject/gitlab/ci/gitlab-ci-inputs.md) for the CI/CD configuration.

Use the interpolation format `$[[ inputs.input-id ]]` to reference the values outside of the header section.
Inputs are evaluated and interpolated when the configuration is fetched during pipeline creation.
When using inputs, interpolation completes before the configuration is merged
with the contents of the .gitlab-ci.yml file.

Keyword type: Header keyword. spec must be declared at the top of the configuration file,
in a header section.

Supported values: A hash of strings representing the expected inputs.

Example of spec:inputs:

```yaml
spec:
  inputs:
    environment:
    job-stage:
---

scan-website:
  stage: $[[ inputs.job-stage ]]
  script: ./scan-website $[[ inputs.environment ]]
```

Additional details:

- Inputs are mandatory unless you use spec:inputs:default
  to set a default value. Avoid mandatory inputs unless you only use inputs with
  include:inputs.
- Inputs expect strings unless you use spec:inputs:type to set a
  different input type.
- A string containing an interpolation block must not exceed 1 MB.
- The string inside an interpolation block must not exceed 1 KB.
- A spec:inputs section can declare at most 500 inputs. Publishing a CI/CD component
  version with more inputs fails. For pipelines, the limit is behind the
  ci_limit_spec_inputs_count feature flag, which is disabled by default.
- You can define input values [when running a new pipeline](by-subject/gitlab/ci/gitlab-ci-inputs.md).

Related topics:

- [Define input parameters with spec:inputs](by-subject/gitlab/ci/gitlab-ci-inputs.md).

##### spec:inputs:default

## spec (cont. 1)

Inputs are mandatory when included, unless you set a default value with spec:inputs:default.

Use default: '' to have no default value.

Keyword type: Header keyword. spec must be declared at the top of the configuration file,
in a header section.

Supported values: A string representing the default value, or ''.

Example of spec:inputs:default:

```yaml
spec:
  inputs:
    website:
    user:
      default: 'test-user'
    flags:
      default: ''
---
# The pipeline configuration would follow...
```

In this example:

- website is mandatory and must be defined.
- user is optional. If not defined, the value is test-user.
- flags is optional. If not defined, it has no value.

Additional details:

- The pipeline fails with a validation error when the input:
  - Uses both default and options, but the default value
    is not one of the listed options.
  - Uses both default and regex, but the default value does not match the regular expression.
  - Value does not match the type.

##### spec:inputs:description

Use description to give a description to a specific input. The description does
not affect the behavior of the input and is only used to help users of the file
understand the input.

Keyword type: Header keyword. spec must be declared at the top of the configuration file,
in a header section.

Supported values: A string representing the description. You can use Markdown.

Example of spec:inputs:description:

```yaml
spec:
  inputs:
    flags:
      description: 'Sample description of the `flags` input details.'
---
# The pipeline configuration would follow...
```

##### spec:inputs:options

- Support for array type inputs [introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/566155) in GitLab 19.0.

Inputs can use options to specify a list of allowed values for an input.
The limit is 50 options per input.

Keyword type: Header keyword. spec must be declared at the top of the configuration file,
in a header section.
