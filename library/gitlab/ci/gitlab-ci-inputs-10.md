---
title: "CI/CD inputs: Predefined interpolation functions (cont. 2)"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/inputs
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use CI/CD inputs: Predefined interpolation functions (cont. 2)."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-inputs.md
  - by-subject/gitlab/ci/gitlab-ci-inputs-9.md
  - by-subject/gitlab/ci/gitlab-ci-inputs-11.md
---

# CI/CD inputs

> Source: https://docs.gitlab.com/ci/inputs · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CI/CD inputs: Predefined interpolation functions (cont. 2).

## Predefined interpolation functions (cont. 2)

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/19368) in GitLab 19.2
  [with a feature flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named ci_interpolation_split_function.
  Disabled by default.
- [Generally available](https://gitlab.com/gitlab-org/gitlab/-/work_items/603990) in GitLab 19.2.
  Feature flag ci_interpolation_split_function removed.

Use split to divide a string input into an array of substrings on a separator. For example:

- split('<separator>')

| Name        | Type   | Description |
| ----------- | ------ | ----------- |
| separator | String | Character or string to split on. |

split strips leading and trailing whitespace from each element and removes empty elements.

Example:

```yaml
spec:
  inputs:
    runner_tags:
      default: 'docker,linux'
---

deploy:
  tags: $[[ inputs.runner_tags | split(',') ]]
  script: echo "Deploying..."
```

In this example, inputs.runner_tags with 'docker,linux' produces ['docker', 'linux'],
which is assigned to tags as an array.

#### default

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/work_items/578504) in GitLab 19.6
  [with a feature flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named ci_interpolation_default_function.
  Enabled by default.
- [Generally available](https://gitlab.com/gitlab-org/gitlab/-/work_items/578504) in GitLab 19.7.
  Feature flag ci_interpolation_default_function removed.

Use default to replace an empty value with a fallback value. A value is empty
when it is null or an empty string. false, 0, and empty arrays are not empty values.

The fallback value can be either:

## Predefined interpolation functions (cont. 3)

- A string in single quotes, for example default('latest'). The string cannot contain '.
- Another input or [component context](by-subject/gitlab/ci/gitlab-ci-components.md) field,
  for example default(inputs.image_tag) or default(component.sha). The field keeps its type,
  for example an array input stays an array. Component context fields must be listed in spec:component.

true, false, numbers, and arrays are not supported as fallback values. To use a fallback value of
another type, set it as the input's default in spec:inputs.

default does not interpolate the fallback value again.

Example:

```yaml
spec:
  component: [version, sha]
  inputs:
    image_tag:
      default: ''
---

build:
  image: registry.example.com/my-component:$[[ inputs.image_tag | default(component.version) | default(component.sha) ]]
  script: echo "Building..."
```

In this example:

- When image_tag is set, the image uses that tag.
- When image_tag is not set and the component is included with a released CI/CD Catalog version,
  for example @1.2.3, the image uses 1.2.3.
- When image_tag is not set and the component is included with a branch or commit SHA,
  component.version is empty, and the image uses the commit SHA of the component.

If you combine default with other functions, you must set default first.
Other functions like truncate return an error when the value is null. For example:

```yaml
$[[ component.version | default(component.sha) | truncate(0,8) ]]
```

The fallback value cannot contain | or ]]. | separates the functions in an interpolation block,
and ]] ends the block.
