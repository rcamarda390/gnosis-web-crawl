---
title: "CI/CD inputs: Predefined interpolation functions"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/inputs
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use CI/CD inputs: Predefined interpolation functions."
relates_to: ["gitlab-ci-inputs", "gitlab-ci-inputs-9", "gitlab-ci-inputs-11"]
---

# CI/CD inputs

> Source: https://docs.gitlab.com/ci/inputs · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use CI/CD inputs: Predefined interpolation functions.

## Predefined interpolation functions

#### `expand_vars`

Use `expand_vars` to expand [CI/CD variables](../variables/_index.md) in the input value.

Only variables you can [use with the `include` keyword](../yaml/includes.md#use-variables-with-include) and which are
not [masked](../variables/_index.md#mask-a-cicd-variable) can be expanded.
[Nested variable expansion](../variables/where_variables_can_be_used.md#nested-variable-expansion) is not supported.

> [!note]
> Environment-scoped project and group variables are not available to `expand_vars`,
> because input interpolation happens during pipeline creation, before jobs can be
> assigned to environments. If `expand_vars` cannot find a matching variable, it leaves
> the literal string (for example, `$MY_VAR`) in the configuration unchanged, which the
> shell might still expand at runtime. If both an environment-scoped variable and a
> non-scoped variable exist with the same name, `expand_vars` uses the non-scoped value.

Example:

```yaml
spec:
  inputs:
    test:
      default: 'test $MY_VAR'
---

test-job:
  script: echo $[[ inputs.test | expand_vars ]]
```

In this example, if `$MY_VAR` is unmasked (exposed in job logs) with a value of `my value`, then the input
would expand to `test my value`.

#### `truncate`

Use `truncate` to shorten the interpolated value. For example:

- `truncate(<offset>,<length>)`

| Name | Type | Description |
| ---- | ---- | ----------- |
| `offset` | Integer | Number of characters to offset by. |
| `length` | Integer | Number of characters to return after the offset. |

Example:

```yaml
$[[ inputs.test | truncate(3,5) ]]
```

Assuming the value of `inputs.test` is `0123456789`, then the output would be `34567`.

#### `posix_escape`

{{< history >}}

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/568289) in GitLab 18.6.

{{< /history >}}

## Predefined interpolation functions (cont. 1)

Use `posix_escape` to escape any POSIX _Bourne shell_ control or meta characters in input values.
`posix_escape` escapes the characters by inserting ` \ ` before relevant characters in the input.

Example:

```yaml
spec:
  inputs:
    test:
      default: |
        A string with single ' and double " quotes and   blanks
---

test-job:
  script: printf '%s\n' $[[ inputs.test | posix_escape ]]
```

In this example, `posix_escape` escapes characters that could be shell control or metadata characters:

```console
$ printf '%s\n' A\ string\ with\ single\ \'\ and\ double\ \"\ quotes\ and\ \ \ blanks
A string with single ' and double " quotes and   blanks
```

The escaped input preserves special characters and spacing as provided.

> [!warning]
> Do not rely on `posix_escape` for security purposes with untrusted input values.

`posix_escape` makes a best-effort attempt to preserve the input value exactly, but some
character combinations could still cause undesired results. Even when using `posix_escape`, it is possible that:

- Shell code included in the string might be executed.
- Single or double quotes might be used to escape any surrounding quoting.
- Variable references could be used to access protected variables.
- Input or output redirection might be used to read or write to local files.
- Unescaped spaces are used by shells to split a string into multiple arguments.

For security purposes you should ensure that your inputs are trusted. You can use:

- The [`spec:input:type`](../yaml/_index.md#specinputstype) `number` or `boolean`, which cannot contain problematic characters.
- The [`spec:input:regex`](../yaml/_index.md#specinputsregex) keyword to prevent problematic inputs.
- The [`spec:input:options`](../yaml/_index.md#specinputsoptions) keyword to define a predefined list of input options.
