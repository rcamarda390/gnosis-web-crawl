---
title: "CI/CD inputs"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/inputs
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use CI/CD inputs."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-inputs-2.md
---

# CI/CD inputs

> Source: https://docs.gitlab.com/ci/inputs · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CI/CD inputs.

- Tier: Free, Premium, Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

- [Generally available](https://gitlab.com/gitlab-com/www-gitlab-com/-/merge_requests/134062) in GitLab 17.0.

Use CI/CD inputs to increase the flexibility of CI/CD configuration. Inputs and [CI/CD variables](by-subject/gitlab/ci/gitlab-ci-variables.md)
can be used in similar ways, but have different benefits:

- Inputs provide typed parameters for reusable templates with built-in validation at pipeline creation time.
  To define specific values when the pipeline runs, use inputs instead of CI/CD variables.
- CI/CD variables offer flexible values that can be defined at multiple levels, but can be modified
  throughout pipeline execution. Use variables for values that need to be accessible in the job's runtime environment.
  You can also use [predefined variables](https://docs.gitlab.com/variables/predefined_variables.md) with [include:rules](by-subject/gitlab/ci/gitlab-ci-yaml.md)
  for dynamic pipeline composition through conditional includes.

## CI/CD Inputs and variables comparison

Inputs:

- Purpose: Defined in CI/CD configurations (templates, components, or .gitlab-ci.yml) and assigned values
  when a pipeline is triggered, allowing consumers to customize reusable CI configurations.
- Modification: Once passed at pipeline initialization, input values are interpolated in the CI/CD
  configuration and remain fixed for the entire pipeline run.
- Scope: Available only in the file where they are defined, whether in the .gitlab-ci.yml or a file
  being included. You can pass them explicitly to other files by using include:inputs,
  or to a pipeline by using trigger:inputs.
- Validation: Provide robust validation capabilities including type checking, regex patterns,
  predefined option lists, and helpful descriptions for users.

CI/CD Variables:

- Purpose: Values that can be set as environment variables during job execution and in various parts
  of the pipeline for passing data between jobs.
- Modification: Can be dynamically generated or modified during pipeline execution through dotenv artifacts,
  conditional rules, or directly in job scripts.
- Scope: Can be defined globally (affecting all jobs), at the job level (affecting only specific jobs),
  or for the entire project or group through the GitLab UI.
- Validation: Key-value pairs with minimal built-in validation, though you can add some controls through
  the GitLab UI for project variables.

## Define input parameters with spec:inputs

Use spec:inputs in the CI/CD configuration [header](by-subject/gitlab/ci/gitlab-ci-yaml.md) to define input parameters that
can be passed to the configuration file.

Use the `$[[ inputs.input-id ]]` interpolation format outside the header section to declare where to use
the inputs.

For example:

```yaml
spec:
  inputs:
    job-stage:
      default: test
    environment:
      default: production
---
scan-website:
  stage: $[[ inputs.job-stage ]]
  script: ./scan-website $[[ inputs.environment ]]
```

In this example, the inputs are job-stage and environment.

You can only use inputs values in the file with the spec section.
To use an input value from a different file added with include,
pass it to the included file explicitly.

With spec:inputs:

- Inputs are mandatory if default is not specified.
- Inputs are evaluated and populated when the configuration is fetched during pipeline creation.
- A string that uses an input, like `echo $[[ inputs.input-id ]]`, must be less than 1 MB.
- An interpolation block, like `$[[ inputs.input-id ]]`, must be less than 1 KB.
- Inputs can use CI/CD variables, but have the same [variable limitations as the include keyword](https://docs.gitlab.com/yaml/includes.md#use-variables-with-include).
- If the file that defines spec:inputs also contains job definitions, add a YAML document
  separator (---) after the header.

Then you set the values for the inputs when you:
