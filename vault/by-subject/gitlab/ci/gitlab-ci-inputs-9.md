---
title: "CI/CD inputs: For a pipeline (cont. 2)"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/inputs
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use CI/CD inputs: For a pipeline (cont. 2)."
relates_to: ["gitlab-ci-inputs", "gitlab-ci-inputs-8", "gitlab-ci-inputs-10"]
---

# CI/CD inputs

> Source: https://docs.gitlab.com/ci/inputs · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use CI/CD inputs: For a pipeline (cont. 2).

## For a pipeline (cont. 2)

```yaml
inputs:
  environment:
    description: "Deployment environment"
    options: ['staging', 'production']
  region:
    default: 'us-east-1'
```

Then you can include the external inputs in your `.gitlab-ci.yml` with `local`:

```yaml
spec:
  include:
    - local: /shared-inputs.yml
---

deploy:
  script: echo "Deploying to $[[ inputs.environment ]] in $[[ inputs.region ]]"
```

If the file is stored outside your project, you can use:

- `project` for files in another GitLab project. Use the full project path and define the filename with `file`.
  You can optionally also define the `ref` to fetch the file from.
- `remote` for a file on another server. Use the full URL to the file.

You can also include multiple input files at the same time, for example:

```yaml
spec:
  include:
    - local: /shared-inputs.yml
    - project: 'my-group/shared-configs'
      ref: main
      file: '/ci/common-inputs.yml'
    - remote: 'https://example.com/ci/shared-inputs.yml'
---
```

> [!note]
> You cannot use `spec:include` for [CI/CD component](../components/_index.md#component-spec-section) inputs.

##### Use external input files in configuration from another project

{{< history >}}

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/590532) in GitLab 19.4 [with a feature flag](../../administration/feature_flags/_index.md) named `ci_spec_include_own_context`. Disabled by default.

{{< /history >}}

> [!flag]
> The availability of this feature is controlled by a feature flag.
> For more information, see the history.

When a configuration file is included from another project, the `spec:include` locations in that file
resolve in the other project's repository and ref.
The project that runs the pipeline does not affect this resolution.

For example, the `templates/deploy.yml` file in the `my-group/pipelines` project defines its inputs in
an external file:

## For a pipeline (cont. 3)

```yaml
spec:
  include:
    - local: shared-inputs.yml
---

deploy:
  script: echo "Deploying to $[[ inputs.environment ]]"
```

Another project includes that file in its own `.gitlab-ci.yml` file:

```yaml
include:
  - project: 'my-group/pipelines'
    ref: main
    file: '/templates/deploy.yml'
```

In this example, `shared-inputs.yml` is read from the `my-group/pipelines` project, not from the project
that runs the pipeline.

#### Override inputs from an external file

{{< history >}}

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/557867) in GitLab 18.9.

{{< /history >}}

Input keys must be unique across all included files and inline specifications.
If the same input key appears in multiple included files, or in an included file and the inline `inputs:` section,
GitLab returns this error:

```plaintext
Duplicate input keys found: environment. Input keys must be unique across all included files and inline specifications.
```

To fix this error, ensure each input key is defined only once, either in an included
file or in the inline `inputs:` section, but not both.

## Specify functions to manipulate input values

You can specify predefined functions in the interpolation block to manipulate the input value.
The format supported is the following:

```yaml
$[[ input.input-id | <function1> | <function2> | ... <functionN> ]]
```

With functions:

- Only [predefined interpolation functions](#predefined-interpolation-functions) are permitted.
- A maximum of 3 functions may be specified in a single interpolation block.
- The functions are executed in the sequence they are specified.

```yaml
spec:
  inputs:
    test:
      default: 'test $MY_VAR'
---

test-job:
  script: echo $[[ inputs.test | expand_vars | truncate(5,8) ]]
```

In this example, assuming the input uses the default value and `$MY_VAR` is an unmasked project variable with value `my value`:

1. First, the function [`expand_vars`](#expand_vars) expands the value to `test my value`.
1. Then [`truncate`](#truncate) applies to `test my value` with a character offset of `5` and length `8`.
1. The output of `script` would be `echo my value`.
