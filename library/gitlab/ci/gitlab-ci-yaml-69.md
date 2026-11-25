---
title: "CI/CD YAML syntax reference: Default variables"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/yaml
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use CI/CD YAML syntax reference: Default variables."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-yaml.md
  - by-subject/gitlab/ci/gitlab-ci-yaml-68.md
  - by-subject/gitlab/ci/gitlab-ci-yaml-70.md
---

# CI/CD YAML syntax reference

> Source: https://docs.gitlab.com/ci/yaml · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CI/CD YAML syntax reference: Default variables.

## Default variables

Variables defined in a top-level variables section act as default variables
for all jobs.

Each default variable is made available to every job in the pipeline, except when
the job already has a variable defined with the same name. The variable defined in the job
[takes precedence](by-subject/gitlab/ci/gitlab-ci-variables.md), so the value of
the default variable with the same name cannot be used in the job.

Like job variables, you cannot use default variables as values for other global keywords,
like [include](https://docs.gitlab.com/ci/includes.md#use-variables-with-include).

Supported values: Variable name and value pairs:

- The name can use only numbers, letters, and underscores (_). In some shells,
  the first character must be a letter.
- The value must be a string.

CI/CD variables [are supported](https://docs.gitlab.com/variables/where_variables_can_be_used.md#gitlab-ciyml-file).

Examples of variables:

```yaml
variables:
  DEPLOY_SITE: "https://example.com/"

deploy_job:
  stage: deploy
  script:
    - deploy-script --url $DEPLOY_SITE --path "/"
  environment: production

deploy_review_job:
  stage: deploy
  variables:
    DEPLOY_SITE: "https://dev.example.com/"
    REVIEW_PATH: "/review"
  script:
    - deploy-review-script --url $DEPLOY_SITE --path $REVIEW_PATH
  environment: production
```

In this example:

- deploy_job has no variables defined. The default DEPLOY_SITE variable is copied to the job
  and can be used in the script section.
- deploy_review_job already has a DEPLOY_SITE variable defined, so the default DEPLOY_SITE
  is not copied to the job. The job also has a REVIEW_PATH job variable defined.
  Both job variables can be used in the script section.

#### variables:description

Use the description keyword to define a description for a default variable.
The description displays with [the prefilled variable name when running a pipeline manually](by-subject/gitlab/ci/gitlab-ci-pipelines.md).

## Default variables (cont. 1)

Keyword type: You can only use this keyword with default variables, not job variables.

Supported values:

- A string. You can use Markdown.

Example of variables:description:

```yaml
variables:
  DEPLOY_NOTE:
    description: "The deployment note. Explain the reason for this deployment."
```

Additional details:

- When used without value, the variable exists in pipelines that were not triggered manually,
  and the default value is an empty string ('').

#### variables:value

Use the value keyword to define a pipeline-level (default) variable's value. When used with
variables: description, the variable value is [prefilled when running a pipeline manually](by-subject/gitlab/ci/gitlab-ci-pipelines.md).

Keyword type: You can only use this keyword with default variables, not job variables.

Supported values:

- A string.

Example of variables:value:

```yaml
variables:
  DEPLOY_ENVIRONMENT:
    value: "staging"
    description: "The deployment target. Change this variable to 'canary' or 'production' if needed."
```

Additional details:

- If used without variables: description, the behavior is
  the same as variables.

#### variables:options

Use variables:options to define an array of values that are [selectable in the UI when running a pipeline manually](by-subject/gitlab/ci/gitlab-ci-pipelines.md).

Must be used with variables: value, and the string defined for value:

- Must also be one of the strings in the options array.
- Is the default selection.

If there is no description,
this keyword has no effect.

Keyword type: You can only use this keyword with default variables, not job variables.

Supported values:

- An array of strings.

Example of variables:options:

## Default variables (cont. 2)

```yaml
variables:
  DEPLOY_ENVIRONMENT:
    value: "staging"
    options:
      - "production"
      - "staging"
      - "canary"
    description: "The deployment target. Set to 'staging' by default."
```
