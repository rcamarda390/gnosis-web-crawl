---
title: "CI/CD pipelines: Run a pipeline manually (cont. 1)"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/pipelines
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use CI/CD pipelines: Run a pipeline manually (cont. 1)."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-pipelines.md
  - by-subject/gitlab/ci/gitlab-ci-pipelines-2.md
  - by-subject/gitlab/ci/gitlab-ci-pipelines-4.md
---

# CI/CD pipelines

> Source: https://docs.gitlab.com/ci/pipelines · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CI/CD pipelines: Run a pipeline manually (cont. 1).

## Run a pipeline manually (cont. 1)

- You must have the Owner role for the project.

The required role depends on what you want to do:

| Action | Minimum role |
|--------|-------------|
| View variable names | Guest |
| View variable values | Developer |
| Configure visibility setting | Owner |

> [!warning]
> When you turn on this setting, users with the Developer role can view variable values that might contain sensitive information from any manual pipeline run. For sensitive data like credentials or tokens, use [protected variables](by-subject/gitlab/ci/gitlab-ci-variables.md) or [external secrets management](by-subject/gitlab/ci/gitlab-ci-secrets.md) instead of manual pipeline variables.

To view manual pipeline variables:

1. In the top bar, select and find your project.
1. In the left sidebar, select >.
1. Select.
1. Go to > and select a pipeline that was run manually.
1. Select the tab.

Variable values are masked by default. If you have the Developer, Maintainer, or Owner role,
you can select the eye icon to reveal values.

#### Prefill variables in manual pipelines

- Markdown rendering on the Run pipeline page [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/441474) in GitLab 17.11.

You can use the [description and value](by-subject/gitlab/ci/gitlab-ci-yaml.md)
keywords to [define pipeline-level (global) variables](by-subject/gitlab/ci/gitlab-ci-variables.md)
that are prefilled when running a pipeline manually. Use the description to explain
information such as what the variable is used for, and what the acceptable values are.
You can use Markdown in the description.

Job-level variables cannot be pre-filled.

In manually-triggered pipelines, the page displays all pipeline-level variables
that have a description defined in the .gitlab-ci.yml file. The description displays
below the variable.

## Run a pipeline manually (cont. 2)

You can change the prefilled value, which [overrides the value](by-subject/gitlab/ci/gitlab-ci-variables.md) for that single pipeline run.
Any variables overridden by using this process are [expanded](by-subject/gitlab/ci/gitlab-ci-variables.md)
and not [masked](by-subject/gitlab/ci/gitlab-ci-variables.md).
If you do not define a value for the variable in the configuration file, the variable name is still listed,
but the value field is blank.

For example:

```yaml
variables:
  DEPLOY_CREDENTIALS:
    description: "The deployment credentials."
  DEPLOY_ENVIRONMENT:
    description: "Select the deployment target. Valid options are: 'canary', 'staging', 'production', or a stable branch of your choice."
    value: "canary"
```

In this example:

- DEPLOY_CREDENTIALS is listed in the page, but with no value set.
  The user is expected to define the value each time the pipeline is run manually.
- DEPLOY_ENVIRONMENT is pre-filled in the page with canary as the default value,
  and the message explains the other options.

> [!note]
> Because of a [known issue](https://gitlab.com/gitlab-org/gitlab/-/issues/382857), projects that use [compliance pipelines](https://docs.gitlab.com/user/compliance/compliance_pipelines.md) can have prefilled variables not appear
> when running a pipeline manually. To workaround this issue,
> [change the compliance pipeline configuration](https://docs.gitlab.com/user/compliance/compliance_pipelines.md#prefilled-variables-are-not-shown).

#### Configure a list of selectable prefilled variable values

You can define an array of CI/CD variable values the user can select from when running a pipeline manually.
These values are in a dropdown list in the page. Add the list of
value options to options and set the default value with value. The string in value
must also be included in the options list.

For example:

## Run a pipeline manually (cont. 3)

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
