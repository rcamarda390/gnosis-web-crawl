---
title: "CI/CD inputs: YAML syntax errors when using inputs in rules"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/inputs
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use CI/CD inputs: YAML syntax errors when using inputs in rules."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-inputs.md
  - by-subject/gitlab/ci/gitlab-ci-inputs-10.md
---

# CI/CD inputs

> Source: https://docs.gitlab.com/ci/inputs · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CI/CD inputs: YAML syntax errors when using inputs in rules.

## YAML syntax errors when using inputs in rules

When you use input to modify rules:if expressions, you might get one of
[a variety of syntax errors](https://docs.gitlab.com/jobs/job_troubleshooting.md#error-this-gitlab-ci-configuration-is-invalid-for-variable-expressions).

These errors are often related to how strings are handled in [CI/CD variable expressions](https://docs.gitlab.com/jobs/job_rules.md#cicd-variable-expressions).
Expressions in rules:if expect a CI/CD variable compared to a quoted string (' or ") or another variable.
When input values are inserted into the rules configuration at pipeline runtime,
the resulting value might not be a quoted string or variable. This mismatch causes the error.

For example, in the configuration to include:

```yaml
spec:
  inputs:
    branch:
      default: $CI_DEFAULT_BRANCH
    branch2:
      default: $CI_DEFAULT_BRANCH
---

job-name:
  rules:
    - if: $CI_COMMIT_REF_NAME == $[[ inputs.branch ]]
    - if: $CI_COMMIT_REF_NAME == $[[ inputs.branch2 ]]
```

Then, in the main configuration file:

```yaml
include:
  inputs:
    branch: $CI_DEFAULT_BRANCH  # Valid
    branch2: main               # Invalid
```

In this example:

- Using branch: $CI_DEFAULT_BRANCH is valid. The if: clause evaluates to
  if: $CI_COMMIT_REF_NAME == $CI_DEFAULT_BRANCH, which is a valid variable expression.
  The variable does not need to be quoted.
- Using branch2: main is invalid. The if: clause evaluates to
  if: $CI_COMMIT_REF_NAME == main, which is invalid because main is a string but is not quoted.

To resolve this issue, make sure expressions remain properly formatted after input values
are inserted into the configuration. This might require additional quote characters.
For example, add quotes to the rules that use string values:

```yaml
rules:
  if: $CI_COMMIT_REF_NAME == "$[[ inputs.branch2 ]]"
```

For interpolation functions like expand_vars,
you might also need to quote the entire if: expression. For example:

## YAML syntax errors when using inputs in rules (cont. 1)

```yaml
spec:
  inputs:
    environment:
      default: "$ENVIRONMENT"
---

$[[ inputs.environment | expand_vars ]] job:
  script: echo
  rules:
    - if: '"$[[ inputs.environment | expand_vars ]]" == "production"'
```

In this example, quoting both the input and the entire if: expression ensures valid
syntax after the input is evaluated. When quotes are nested, use " for the inner
quotes and ' for the outer quotes, or the inverse.

Jobs names do not need to be quoted.

## Input value looks like #<Gitlab::Ci::Config::Yaml::Tags::Reference...>

An input value might contain a string like #<Gitlab::Ci::Config::Yaml::Tags::Reference:0x000079ec9b09bda0>
instead of your expected value.

This happens when you use a [!reference tag](https://docs.gitlab.com/yaml/yaml_optimization.md#reference-tags)
as an input value. For example:

```yaml
.my-shared-list:
  - value1
  - value2

include:
  - local: include.yml
    inputs:
      my_input: !reference [.my-shared-list]
```

Inputs are interpolated before reference tags, so the input resolves to the reference tag's
internal object. For an alternative, you can define an array input in an
external file and
extend it with additional items.
