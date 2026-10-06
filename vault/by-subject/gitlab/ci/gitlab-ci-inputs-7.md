---
title: "CI/CD inputs: For configuration added with `include`"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/inputs
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use CI/CD inputs: For configuration added with `include`."
relates_to: ["gitlab-ci-inputs", "gitlab-ci-inputs-6", "gitlab-ci-inputs-8"]
---

# CI/CD inputs

> Source: https://docs.gitlab.com/ci/inputs · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use CI/CD inputs: For configuration added with `include`.

## For configuration added with `include`

Use [`include:inputs`](../yaml/_index.md#includeinputs) to set the values for inputs
when the included configuration is added to the pipeline, including for:

- [CI/CD components](../components/_index.md)
- Any other configuration added with `include`.

For example, to include and set the input values for `scan-website-job.yml` from the
[input configuration example](#input-configuration):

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
| `job-prefix`     | `some-service-` | Must be explicitly defined. |
| `job-stage`      | `test`          | Not defined in `include:inputs`, so the value comes from `spec:inputs:default` in the included configuration. |
| `environment`    | `staging`       | Must be explicitly defined, and must match one of the values in `spec:inputs:options` in the included configuration. |
| `concurrency`    | `2`             | Must be a numeric value to match the `spec:inputs:type` set to `number` in the included configuration. Overrides the default value. |
| `version`        | `v1.3.2`        | Must be explicitly defined, and must match the regular expression in the `spec:inputs:regex` in the included configuration. |
| `export_results` | `false`         | Must be either `true` or `false` to match the `spec:inputs:type` set to `boolean` in the included configuration. Overrides the default value. |

Input values are only available in the same file as the `spec` section defining them.
A file added with `include` cannot access inputs defined in other files, or the including file.
To use a value from an included file, pass it explicitly with `include:inputs`.

## For configuration added with `include` (cont. 1)

> [!note]
> Do not use a [`!reference` tag](../yaml/yaml_optimization.md#reference-tags) as an input
> value or in an input `default:`, because [tags are resolved after inputs are interpolated](#input-value-looks-like-gitlabciconfigyamltagsreference).

#### With multiple `include` entries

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
