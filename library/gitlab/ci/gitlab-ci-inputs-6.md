---
title: "CI/CD inputs: Set input values"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/inputs
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use CI/CD inputs: Set input values."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-inputs.md
  - by-subject/gitlab/ci/gitlab-ci-inputs-5.md
  - by-subject/gitlab/ci/gitlab-ci-inputs-7.md
---

# CI/CD inputs

> Source: https://docs.gitlab.com/ci/inputs · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CI/CD inputs: Set input values.

## Set input values

You can set input values in your pipeline configuration or when you trigger a pipeline.

After the pipeline starts, you cannot fetch any used input values. If a value is safe to expose,
you can output the value in a job log for future reference, or save it in an artifact.

## For configuration added with include

Use [include:inputs](by-subject/gitlab/ci/gitlab-ci-yaml.md) to set the values for inputs
when the included configuration is added to the pipeline, including for:

- [CI/CD components](by-subject/gitlab/ci/gitlab-ci-components.md)
- Any other configuration added with include.

For example, to include and set the input values for scan-website-job.yml from the
input configuration example:

```yaml
include:
  - local: 'scan-website-job.yml'
    inputs:
      job-prefix: 'some-service-'
      environment: 'staging'
      concurrency: 2
      version: 'v1.3.2'
      export_results: false
```

In this example, the inputs for the included configuration are:

| Input            | Value           | Details |
|------------------|-----------------|---------|
| job-prefix     | some-service- | Must be explicitly defined. |
| job-stage      | test          | Not defined in include:inputs, so the value comes from spec:inputs:default in the included configuration. |
| environment    | staging       | Must be explicitly defined, and must match one of the values in spec:inputs:options in the included configuration. |
| concurrency    | 2             | Must be a numeric value to match the spec:inputs:type set to number in the included configuration. Overrides the default value. |
| version        | v1.3.2        | Must be explicitly defined, and must match the regular expression in the spec:inputs:regex in the included configuration. |
| export_results | false         | Must be either true or false to match the spec:inputs:type set to boolean in the included configuration. Overrides the default value. |

Input values are only available in the same file as the spec section defining them.
A file added with include cannot access inputs defined in other files, or the including file.
To use a value from an included file, pass it explicitly with include:inputs.

## For configuration added with include (cont. 1)

> [!note]
> Do not use a [!reference tag](https://docs.gitlab.com/yaml/yaml_optimization.md#reference-tags) as an input
> value or in an input default:, because tags are resolved after inputs are interpolated.

#### With multiple include entries

Inputs must be specified separately for each include entry. For example:

```yaml
include:
  - component: $CI_SERVER_FQDN/the-namespace/the-project/the-component@1.0
    inputs:
      stage: my-stage
  - local: path/to/file.yml
    inputs:
      stage: my-stage
```
