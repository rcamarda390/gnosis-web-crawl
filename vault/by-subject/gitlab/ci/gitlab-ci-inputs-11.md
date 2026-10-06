---
title: "CI/CD inputs: Predefined interpolation functions (cont. 2)"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/inputs
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use CI/CD inputs: Predefined interpolation functions (cont. 2)."
relates_to: ["gitlab-ci-inputs", "gitlab-ci-inputs-10", "gitlab-ci-inputs-12"]
---

# CI/CD inputs

> Source: https://docs.gitlab.com/ci/inputs · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use CI/CD inputs: Predefined interpolation functions (cont. 2).

## Predefined interpolation functions (cont. 2)

If you combine `posix_escape` with `expand_vars`, you must set `expand_vars` first.
Otherwise `posix_escape` would escape the `$` in the variable, preventing expansion.
For example:

```yaml
test-job:
  script: echo $[[ inputs.test | expand_vars | posix_escape ]]
```

#### `split`

{{< history >}}

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/19368) in GitLab 19.2
  [with a feature flag](../../administration/feature_flags/_index.md) named `ci_interpolation_split_function`.
  Disabled by default.
- [Generally available](https://gitlab.com/gitlab-org/gitlab/-/work_items/603990) in GitLab 19.2.
  Feature flag `ci_interpolation_split_function` removed.

{{< /history >}}

Use `split` to divide a string input into an array of substrings on a separator. For example:

- `split('<separator>')`

| Name        | Type   | Description |
| ----------- | ------ | ----------- |
| `separator` | String | Character or string to split on. |

`split` strips leading and trailing whitespace from each element and removes empty elements.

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

In this example, `inputs.runner_tags` with `'docker,linux'` produces `['docker', 'linux']`,
which is assigned to `tags` as an array.

## YAML syntax errors when using `inputs` in `rules`

When you use input to modify `rules:if` expressions, you might get one of
[a variety of syntax errors](../jobs/job_troubleshooting.md#error-this-gitlab-ci-configuration-is-invalid-for-variable-expressions).

These errors are often related to how strings are handled in [CI/CD variable expressions](../jobs/job_rules.md#cicd-variable-expressions).
Expressions in `rules:if` expect a CI/CD variable compared to a quoted string (`'` or `"`) or another variable.
When input values are inserted into the `rules` configuration at pipeline runtime,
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

- Using `branch: $CI_DEFAULT_BRANCH` is valid. The `if:` clause evaluates to
  `if: $CI_COMMIT_REF_NAME == $CI_DEFAULT_BRANCH`, which is a valid variable expression.
  The variable does not need to be quoted.
- Using `branch2: main` is invalid. The `if:` clause evaluates to
  `if: $CI_COMMIT_REF_NAME == main`, which is invalid because `main` is a string but is not quoted.

To resolve this issue, make sure expressions remain properly formatted after input values
are inserted into the configuration. This might require additional quote characters.
For example, add quotes to the rules that use string values:

```yaml
rules:
  if: $CI_COMMIT_REF_NAME == "$[[ inputs.branch2 ]]"
```

For interpolation functions like [`expand_vars`](#expand_vars),
you might also need to quote the entire `if:` expression. For example:

## YAML syntax errors when using `inputs` in `rules` (cont. 1)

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

In this example, quoting both the input and the entire `if:` expression ensures valid
syntax after the input is evaluated. When quotes are nested, use `"` for the inner
quotes and `'` for the outer quotes, or the inverse.

Jobs names do not need to be quoted.
