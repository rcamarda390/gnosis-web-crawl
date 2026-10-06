---
title: "CI/CD inputs: Input types (cont. 1)"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/inputs
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use CI/CD inputs: Input types (cont. 1)."
relates_to: ["gitlab-ci-inputs", "gitlab-ci-inputs-3", "gitlab-ci-inputs-5"]
---

# CI/CD inputs

> Source: https://docs.gitlab.com/ci/inputs · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use CI/CD inputs: Input types (cont. 1).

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

Array inputs must be formatted as JSON, for example `["array-input-1", "array-input-2"]`,
when manually passing inputs for:

- [Manually run pipelines](../pipelines/_index.md#run-a-pipeline-manually).
- The [pipeline triggers API](../../api/pipeline_triggers.md#trigger-a-pipeline-with-a-token).
- The [pipelines API](../../api/pipelines.md#create-a-new-pipeline).
- Git [push options](../../topics/git/commit.md#push-options-for-gitlab-cicd)
- [Pipeline schedules](../pipelines/schedules.md#create-a-pipeline-schedule)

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

With an input value of `[shared-tag-1, shared-tag-2]`, `test_job` uses
`[shared-tag-1, shared-tag-2, additional-tag]`.

The input must be the entire array item. When an array item combines the input with other
text, for example `- prefix-$[[ inputs.tags ]]`, GitLab
[interpolates the input as a string](#input-types) instead. The item then becomes a single string
that contains the array's string representation.

##### Array inputs with options

{{< history >}}

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/566155) in GitLab 19.0.

{{< /history >}}

You can define a list of options to restrict the allowed values for array inputs.
When you run a pipeline manually, the UI displays a multi-select dropdown list
instead of a text field. For example:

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

{{< history >}}

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/work_items/587657) in GitLab 18.10 [with a feature flag](../../administration/feature_flags/_index.md) named `ci_inputs_array_index_operator`. Disabled by default.
- [Generally available](https://gitlab.com/gitlab-org/gitlab/-/work_items/587657) in GitLab 18.11. Feature flag `ci_inputs_array_index_operator` removed.

{{< /history >}}

Use bracket notation with an index number to access individual elements of an array input.
Array items are indexed with positive numbers, in the order they are defined in the YAML array.
The `[0]` index item is the first item in the array.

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

For multi-dimensional arrays, use multiple indices in a row. For example, you can use `[0][1]` for a 2-dimensional array:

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
