---
title: "CI/CD YAML syntax reference: spec (cont. 2)"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/yaml
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use CI/CD YAML syntax reference: spec (cont. 2)."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-yaml.md
  - by-subject/gitlab/ci/gitlab-ci-yaml-11.md
  - by-subject/gitlab/ci/gitlab-ci-yaml-13.md
---

# CI/CD YAML syntax reference

> Source: https://docs.gitlab.com/ci/yaml · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CI/CD YAML syntax reference: spec (cont. 2).

## spec (cont. 2)

Supported values: An array of input options.

Example of spec:inputs:options:

```yaml
spec:
  inputs:
    environment:
      options:
        - development
        - staging
        - production
---
# The pipeline configuration would follow...
```

In this example:

- environment is mandatory and must be defined with one of the values in the list.

Additional details:

- The pipeline fails with a validation error when:
  - The input uses both options and default, but the default value
    is not one of the listed options.
  - Any of the input options do not match the type, which can
    be either string or number, but not boolean when using options.

##### spec:inputs:regex

Use spec:inputs:regex to specify a regular expression that the input must match.

Keyword type: Header keyword. spec must be declared at the top of the configuration file,
in a header section.

Supported values: Must be a regular expression.

Example of spec:inputs:regex:

```yaml
spec:
  inputs:
    version:
      regex: ^v\d\.\d+(\.\d+)?$
---
# The pipeline configuration would follow...
```

In this example, inputs of v1.0 or v1.2.3 match the regular expression and pass validation.
An input of v1.A.B does not match the regular expression and fails validation.

Additional details:

- inputs:regex can only be used with a type of string,
  not number or boolean.
- Do not enclose the regular expression with the / character. For example, use regex.*,
  not /regex.*/.
- inputs:regex uses [RE2](https://github.com/google/re2/wiki/Syntax) to parse regular expressions.
- Validation of the input against the regular expression happens before variable expansion.
  If the input text includes a variable name, the raw value of the input (the variable name)
  is validated, not the variable value.

##### spec:inputs:rules

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/582671) in GitLab 18.7.

## spec (cont. 3)

Use spec:inputs:rules to define conditional options and default values for an input
based on the values of other inputs.

Keyword type: Header keyword. spec must be declared at the top of the configuration file,
in a header section.

Supported values: An array of rule objects. Each rule can have:

- if: A conditional expression to check input values, using [`$[[ inputs.input-id ]]` syntax](../inputs/_index.md#define-input-parameters-with-specinputs).
- options: An array of allowed values for the input.
- default: The default value for the input when this rule matches. Use [default: null](by-subject/gitlab/ci/gitlab-ci-inputs.md) to allow users to enter their own value for the input.

Example of spec:inputs:rules:

```yaml
spec:
  inputs:
    environment:
      options: ['development', 'production']
      default: 'development'

    instance_type:
      description: 'VM instance size'
      rules:
        - if: $[[ inputs.environment ]] == 'development'
          options: ['small', 'medium']
          default: 'small'
        - if: $[[ inputs.environment ]] == 'production'
          options: ['large', 'xlarge']
          default: 'large'
---

deploy:
  script: echo "Deploying $[[ inputs.instance_type ]] instance"
```

In this example, when environment is development, users can only select small or
medium instances. When environment is production, only large or xlarge instances
are available.

Additional details:

- Rules are evaluated in order. The first rule with a matching if condition is used.
- A rule without an if condition acts as a fallback when no other rules match.
- Fallback rules must define options with at least one value.
- All rules with options must also define a default value that exists in the options list.
- You cannot use both rules and top-level options or default for the same input.

Related topics:
