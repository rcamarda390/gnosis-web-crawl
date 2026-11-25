---
title: "CI/CD inputs: Define conditional input options with spec:inputs:rules (cont. 1)"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/inputs
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use CI/CD inputs: Define conditional input options with spec:inputs:rules (cont. 1)."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-inputs.md
  - by-subject/gitlab/ci/gitlab-ci-inputs-4.md
  - by-subject/gitlab/ci/gitlab-ci-inputs-6.md
---

# CI/CD inputs

> Source: https://docs.gitlab.com/ci/inputs · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CI/CD inputs: Define conditional input options with spec:inputs:rules (cont. 1).

## Define conditional input options with spec:inputs:rules (cont. 1)

```yaml
spec:
  inputs:
    cloud_provider:
      options: ['aws', 'gcp', 'azure']
      default: 'aws'
      description: 'Cloud provider'

    environment:
      options: ['development', 'staging', 'production']
      default: 'development'
      description: 'Target environment'

    instance_type:
      description: 'VM instance type'
      rules:
        - if: $[[ inputs.cloud_provider ]] == 'aws' && $[[ inputs.environment ]] == 'development'
          options: ['t3.micro', 't3.small']
          default: 't3.micro'
        - if: $[[ inputs.cloud_provider ]] == 'aws' && $[[ inputs.environment ]] == 'production'
          options: ['t3.xlarge', 't3.2xlarge', 'm5.xlarge']
          default: 't3.xlarge'
        - if: $[[ inputs.cloud_provider ]] == 'gcp'
          options: ['e2-micro', 'e2-small', 'e2-standard-4']
          default: 'e2-micro'
        - if: $[[ inputs.cloud_provider ]] == 'azure'
          options: ['Standard_B1s', 'Standard_B2s', 'Standard_D2s_v3']
          default: 'Standard_B1s'
        - options: ['small', 'medium', 'large']  # Fallback for any other case
          default: 'small'
---

deploy:
  script: |
    echo "Deploying to $[[ inputs.cloud_provider ]]"
    echo "Environment: $[[ inputs.environment ]]"
    echo "Instance: $[[ inputs.instance_type ]]"
```

In this example:

- When cloud_provider is aws and environment is development, the user can select
  from t3.micro or t3.small instance types, with t3.micro as the default.
- When cloud_provider is aws and environment is production, different instance
  types are available (t3.xlarge, t3.2xlarge, m5.xlarge).
- When cloud_provider is gcp, GCP-specific instance types are available regardless
  of the environment.
- If none of the conditions match, the fallback rule provides generic size options.

You can also use the || (OR) operator to match multiple conditions. For example:

## Define conditional input options with spec:inputs:rules (cont. 2)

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

In this example, the requires_approval input is set to true when deployment_type is either
canary or blue-green. In all other cases, the default is false and both true and false are allowed options.

## Allow user-entered values with default: null

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/218804) in GitLab 18.9.

Use spec:inputs:rules with default: null and without options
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
  script: 'echo "Config: $[[ inputs.custom_config ]]"'
```

In this example, when deployment_type is custom, the custom_config input appears on
the page and users must enter a value for it.

## Use boolean inputs with spec:inputs:rules

You can use boolean inputs in rule conditions. Boolean values can be compared using boolean literals (true/false):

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

In this example, when publish is true, publish_stage defaults to publish. When publish is false,
it defaults to test.
