---
title: "CI/CD inputs: Define conditional input options with `spec:inputs:rules` (cont. 2)"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/inputs
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use CI/CD inputs: Define conditional input options with `spec:inputs:rules` (cont. 2)."
relates_to: ["gitlab-ci-inputs", "gitlab-ci-inputs-5", "gitlab-ci-inputs-7"]
---

# CI/CD inputs

> Source: https://docs.gitlab.com/ci/inputs · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use CI/CD inputs: Define conditional input options with `spec:inputs:rules` (cont. 2).

## Define conditional input options with `spec:inputs:rules` (cont. 2)

```yaml
spec:
  inputs:
    deployment_type:
      options: ['canary', 'blue-green', 'rolling', 'recreate']
      default: 'rolling'

    requires_approval:
      description: 'Whether deployment requires manual approval'
      rules:
        - if: $[[ inputs.deployment_type ]] == 'canary' || $[[ inputs.deployment_type ]] == 'blue-green'
          options: ['true']
          default: 'true'
        - options: ['true', 'false']
          default: 'false'
---

deploy:
  script: echo "Deploying with $[[ inputs.deployment_type ]] strategy"
```

In this example, the `requires_approval` input is set to `true` when `deployment_type` is either
`canary` or `blue-green`. In all other cases, the default is `false` and both `true` and `false` are allowed options.

## Allow user-entered values with `default: null`

{{< history >}}

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/218804) in GitLab 18.9.

{{< /history >}}

Use `spec:inputs:rules` with `default: null` and without `options`
so users can enter their own value, such as environment names or test configurations.

For example:

```yaml
spec:
  inputs:
    deployment_type:
      options: ['standard', 'custom']
      default: 'standard'

    custom_config:
      description: 'Custom configuration value'
      rules:
        - if: $[[ inputs.deployment_type ]] == 'custom'
          default: null
---

deploy:
  script: echo "Config: $[[ inputs.custom_config ]]"
```

In this example, when `deployment_type` is `custom`, the `custom_config` input appears on
the **Run new pipeline** page and users must enter a value for it.

## Use boolean inputs with `spec:inputs:rules`

You can use boolean inputs in rule conditions. Boolean values can be compared using boolean literals (`true`/`false`):

```yaml
spec:
  inputs:
    publish:
      type: boolean
      default: true

    publish_stage:
      rules:
        - if: $[[ inputs.publish ]] == true
          default: 'publish'
        - if: $[[ inputs.publish ]] == false
          default: 'test'
---

job:
  stage: $[[ inputs.publish_stage ]]
  script: echo "Publishing is $[[ inputs.publish ]]"
```

In this example, when `publish` is `true`, `publish_stage` defaults to `publish`. When `publish` is `false`,
it defaults to `test`.

## Set input values

You can set input values in your pipeline configuration or when you trigger a pipeline.

After the pipeline starts, you cannot fetch any used input values. If a value is safe to expose,
you can output the value in a job log for future reference, or save it in an artifact.
