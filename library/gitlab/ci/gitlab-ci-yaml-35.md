---
title: "CI/CD YAML syntax reference: inputs (cont. 1)"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/yaml
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use CI/CD YAML syntax reference: inputs (cont. 1)."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-yaml.md
  - by-subject/gitlab/ci/gitlab-ci-yaml-34.md
  - by-subject/gitlab/ci/gitlab-ci-yaml-36.md
---

# CI/CD YAML syntax reference

> Source: https://docs.gitlab.com/ci/yaml · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CI/CD YAML syntax reference: inputs (cont. 1).

## inputs (cont. 1)

All job inputs must have a default value defined with default.

Keyword type: Job keyword. You can use it only as part of a job.

Supported values: Any value matching the input's type.

Example of inputs:default:

```yaml
test_job:
  inputs:
    environment:
      default: staging
    timeout:
      type: number
      default: 30
```

#### inputs:type

Use type to define the data type of the input value.

Keyword type: Job keyword. You can use it only as part of a job.

Supported values:

- string (default)
- number
- boolean
- array.

Example of inputs:type:

```yaml
test_job:
  inputs:
    count:
      type: number
      default: 5
    enabled:
      type: boolean
      default: true
```

#### inputs:description

Use description to provide information about the input's purpose.
The description does not affect the input's behavior.

Keyword type: Job keyword. You can use it only as part of a job.

Supported values: A string.

Example of inputs:description:

```yaml
deploy_job:
  inputs:
    environment:
      default: staging
      description: Target deployment environment
```

#### inputs:options

Use options to specify a list of allowed values for an input.

The input value must match one of the listed options exactly (case-sensitive).
Validation fails if the value does not match an option.

Keyword type: Job keyword. You can use it only as part of a job.

Supported values: An array of allowed values.

Example of inputs:options:

```yaml
deploy_job:
  inputs:
    environment:
      default: staging
      options: [development, staging, production]
```

#### inputs:regex

Use regex to specify a regular expression pattern that the input value must match.

Validation fails if the value does not match the regular expression.

Keyword type: Job keyword. You can use it only as part of a job.

Supported values: A regular expression string.

Example of inputs:regex:

## inputs (cont. 2)

```yaml
deploy_job:
  inputs:
    version:
      default: v1.0.0
      regex: ^v\d+\.\d+\.\d+$
```

In this example, an input value of v1.1.1 passes the regex validation, but an input of
v1.1.1-beta does not.

## inherit

Use inherit to [control inheritance of default keywords and variables](by-subject/gitlab/ci/gitlab-ci-jobs.md).

#### inherit:default

Use inherit:default to control the inheritance of default keywords.

Keyword type: Job keyword. You can use it only as part of a job.

Supported values:

- true (default) or false to enable or disable the inheritance of all default keywords.
- A list of specific default keywords to inherit.

Example of inherit:default:

```yaml
default:
  retry: 2
  image: ruby:3.0
  interruptible: true

job1:
  script: echo "This job does not inherit any default keywords."
  inherit:
    default: false

job2:
  script: echo "This job inherits only the two listed default keywords. It does not inherit 'interruptible'."
  inherit:
    default:
      - retry
      - image
```

Additional details:

- You can also list default keywords to inherit on one line: default: [keyword1, keyword2]

#### inherit:variables

Use inherit:variables to control the inheritance of default variables keywords.

Keyword type: Job keyword. You can use it only as part of a job.

Supported values:

- true (default) or false to enable or disable the inheritance of all default variables.
- A list of specific variables to inherit.

Example of inherit:variables:

```yaml
variables:
  VARIABLE1: "This is default variable 1"
  VARIABLE2: "This is default variable 2"
  VARIABLE3: "This is default variable 3"

job1:
  script: echo "This job does not inherit any default variables."
  inherit:
    variables: false

job2:
  script: echo "This job inherits only the two listed default variables. It does not inherit 'VARIABLE3'."
  inherit:
    variables:
      - VARIABLE1
      - VARIABLE2
```

Additional details:

- You can also list default variables to inherit on one line: variables: [VARIABLE1, VARIABLE2]
