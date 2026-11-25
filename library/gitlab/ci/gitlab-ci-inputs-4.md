---
title: "CI/CD inputs: Input types (cont. 2)"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/inputs
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use CI/CD inputs: Input types (cont. 2)."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-inputs.md
  - by-subject/gitlab/ci/gitlab-ci-inputs-3.md
  - by-subject/gitlab/ci/gitlab-ci-inputs-5.md
---

# CI/CD inputs

> Source: https://docs.gitlab.com/ci/inputs · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CI/CD inputs: Input types (cont. 2).

## Input types (cont. 2)

```yaml
spec:
  inputs:
    runner_tags:
      type: array
      default: ["docker"]
      options:
        - docker
        - linux
        - gpu
        - macos
---

test:
  script:
    - run_tests.sh
  tags: $[[ inputs.runner_tags ]]
```

The pipeline fails to start if any value in the array input does not match a listed option.

##### Access individual array elements

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/work_items/587657) in GitLab 18.10 [with a feature flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named ci_inputs_array_index_operator. Disabled by default.
- [Generally available](https://gitlab.com/gitlab-org/gitlab/-/work_items/587657) in GitLab 18.11. Feature flag ci_inputs_array_index_operator removed.

Use bracket notation with an index number to access individual elements of an array input.
Array items are indexed with positive numbers, in the order they are defined in the YAML array.
The [0] index item is the first item in the array.

For example:

```yaml
spec:
  inputs:
    supported_versions:
      type: array
      default:
        - '2.0'
        - '1.0'
        - '0.1'
---

job:
  script:
    # Outputs: 'Latest version is 2.0'
    - echo 'Latest version is $[[ inputs.supported_versions[0] ]]'
```

You can chain array indexing with dot notation to access nested values:

```yaml
spec:
  inputs:
    servers:
      type: array
      default:
        - host: server1.example.com
          port: 8080
---

job:
  script:
    - curl "https://$[[ inputs.servers[0].host ]]:$[[ inputs.servers[0].port ]]"
```

For multi-dimensional arrays, use multiple indices in a row. For example, you can use [0][1] for a 2-dimensional array:

```yaml
spec:
  inputs:
    matrix:
      type: array
      default:
        - ['a', 'b']
        - ['c', 'd']
---

job:
  script:
    # Outputs: 'b'
    - echo $[[ inputs.matrix[0][1] ]]
```

You can chain together a maximum of 5 indices per segment, for example arr[0][1][2][3][4].

## Input types (cont. 3)

#### Multi-line input string values

Inputs support different value types. You can pass multi-string values using the following format:

```yaml
spec:
  inputs:
    closed_message:
      description: Message to announce when an issue is closed.
      default: 'Hi {{author}} :wave:,

        Based on the policy for inactive issues, this is now being closed.

        If this issue requires further attention, reopen this issue.'
---
```

## Define conditional input options with spec:inputs:rules

- [Introduced](https://gitlab.com/groups/gitlab-org/-/epics/18546) in GitLab 18.7.

Use [spec:inputs:rules](by-subject/gitlab/ci/gitlab-ci-yaml.md) to define different options and default values for an input
based on the values of other inputs. You can use this configuration when one input should have different
allowed values depending on the context provided by other inputs.

Each rule in the rules list can have:

- if: An expression that checks the values of one or more inputs to determine when this rule applies. Uses the same syntax as
  [`$[[ inputs.input-id ]]` interpolation](#define-input-parameters-with-specinputs).
- options: A list of allowed values for the input when this rule matches.
- default: The default value to use when this rule matches.

Rules are evaluated in order. The first rule with a matching if condition is used.
The last rule without an if condition acts as a fallback when no other rules match.

For example, to define instance types that vary based on cloud provider and environment:
