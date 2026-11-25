---
title: "CI/CD inputs: Input types"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/inputs
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use CI/CD inputs: Input types."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-inputs.md
  - by-subject/gitlab/ci/gitlab-ci-inputs-2.md
  - by-subject/gitlab/ci/gitlab-ci-inputs-4.md
---

# CI/CD inputs

> Source: https://docs.gitlab.com/ci/inputs · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CI/CD inputs: Input types.

## Input types

You can specify that an input must use a specific type with the optional spec:inputs:type keyword.

The input types are:

- array
- boolean
- number
- string (default when not specified)

When an input replaces an entire YAML value in the CI/CD configuration, it is interpolated
into the configuration as its specified type. For example:

```yaml
spec:
  inputs:
    array_input:
      type: array
    boolean_input:
      type: boolean
    number_input:
      type: number
    string_input:
      type: string
---

test_job:
  allow_failure: $[[ inputs.boolean_input ]]
  needs: $[[ inputs.array_input ]]
  parallel: $[[ inputs.number_input ]]
  script: $[[ inputs.string_input ]]
```

When an input is inserted into a YAML value as part of a larger string, the input
is always interpolated as a string. For example:

```yaml
spec:
  inputs:
    port:
      type: number
---

test_job:
  script: curl "https://gitlab.com:$[[ inputs.port ]]"
```

#### Array type

The content of the items in an array type can be any valid YAML map, sequence, or scalar. Do not use
more complex YAML features like [!reference](https://docs.gitlab.com/yaml/yaml_optimization.md#reference-tags), which
can produce unexpected results in input values.
To reuse a list across configuration files, define an array input in an
external file. You can then
extend it with additional items.

When using the value of an array input in a string (for example
`echo "My rules: $[[ inputs.rules-config ]]"` in your script: section), you might see unexpected results.
The array input is converted to its string representation, which might not match your expectations for
complex YAML structures such as maps.

## Input types (cont. 1)

```yaml
spec:
  inputs:
    rules-config:
      type: array
      default:
        - if: $CI_PIPELINE_SOURCE == "merge_request_event"
          when: manual
        - if: $CI_PIPELINE_SOURCE == "schedule"
---

test_job:
  rules: $[[ inputs.rules-config ]]
  script: ls
```

Array inputs must be formatted as JSON, for example ["array-input-1", "array-input-2"],
when manually passing inputs for:

- [Manually run pipelines](by-subject/gitlab/ci/gitlab-ci-pipelines.md).
- The [pipeline triggers API](https://docs.gitlab.com/api/pipeline_triggers.md#trigger-a-pipeline-with-a-token).
- The [pipelines API](https://docs.gitlab.com/api/pipelines.md#create-a-new-pipeline).
- Git [push options](https://docs.gitlab.com/topics/git/commit.md#push-options-for-gitlab-cicd)
- [Pipeline schedules](https://docs.gitlab.com/pipelines/schedules.md#create-a-pipeline-schedule)

##### Extend an array input with additional items

When an array input is an entire item in an array, its items are added to the surrounding
array rather than nested inside it. Use this to extend a shared list with additional items:

```yaml
spec:
  inputs:
    tags:
      type: array
---

test_job:
  tags:
    - $[[ inputs.tags ]]
    - additional-tag
  script: ls
```

With an input value of [shared-tag-1, shared-tag-2], test_job uses
[shared-tag-1, shared-tag-2, additional-tag].

The input must be the entire array item. When an array item combines the input with other
text, for example `- prefix-$[[ inputs.tags ]]`, GitLab
interpolates the input as a string instead. The item then becomes a single string
that contains the array's string representation.

##### Array inputs with options

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/566155) in GitLab 19.0.

You can define a list of options to restrict the allowed values for array inputs.
When you run a pipeline manually, the UI displays a multi-select dropdown list
instead of a text field. For example:
