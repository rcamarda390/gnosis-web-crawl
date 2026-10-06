---
title: "CI/CD variables: CI/CD variable precedence (cont. 2)"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/variables
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use CI/CD variables: CI/CD variable precedence (cont. 2)."
relates_to: ["gitlab-ci-variables", "gitlab-ci-variables-6", "gitlab-ci-variables-8"]
---

# CI/CD variables

> Source: https://docs.gitlab.com/ci/variables · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use CI/CD variables: CI/CD variable precedence (cont. 2).

## CI/CD variable precedence (cont. 2)

```yaml
variables:
  DEPLOY_TARGET: "staging"

deploy:
  variables:
    DEPLOY_TARGET: "review"
  script:
    - echo "Deploying to $DEPLOY_TARGET"
```

In this example:

- The `deploy` job prints `Deploying to production`, because a project variable outranks both
  values set in the `.gitlab-ci.yml` file.
- Without the project variable, the job prints `Deploying to review`, because a variable defined
  in a job outranks a default variable.
- If you run the pipeline manually and set `DEPLOY_TARGET` to `canary`, the job prints
  `Deploying to canary`, because a pipeline variable outranks a project variable.

Additional details:

- Values from [`secrets`](../yaml/_index.md#secrets) are not part of this order of precedence.
  The runner retrieves them from the external secrets manager when the job runs.

- [Inputs](../inputs/_index.md) are not CI/CD variables and take no part in this order of precedence.
  GitLab replaces inputs with their values when the pipeline is created, so a project, group, or
  instance variable cannot change an input value.

## Use pipeline variables

Pipeline variables are variables that are specified when running a new pipeline.

> [!note]
> In [GitLab 17.7](../../update/deprecations.md#increased-default-security-for-use-of-pipeline-variables)
> and later, [pipeline inputs](../inputs/_index.md#for-a-pipeline) are recommended over passing pipeline variables.
> For enhanced security, you should [disable pipeline variables](#restrict-pipeline-variables) when using inputs.

Prerequisites:

- You must have the Developer role in the project.

You can specify a pipeline variable when you:

- [Run a pipeline manually](../jobs/job_control.md#specify-variables-when-running-manual-jobs) in the UI.
- Create a [scheduled pipeline](../pipelines/schedules.md#create-a-pipeline-schedule).
- Create a pipeline by using [the `pipelines` API endpoint](../../api/pipelines.md#create-a-new-pipeline).
- Create a pipeline by using [the `triggers` API endpoint](../triggers/_index.md#pass-cicd-variables-in-the-api-call).
- Use [push options](../../topics/git/commit.md#push-options-for-gitlab-cicd).
- Pass variables to a downstream pipeline by using either the [`variables` keyword](../pipelines/downstream_pipelines.md#pass-cicd-variables-to-a-downstream-pipeline),
  [`trigger:forward` keyword](../yaml/_index.md#triggerforward) or [`dotenv` variables](../pipelines/downstream_pipelines.md#pass-dotenv-variables-created-in-a-job).

These variables have high precedence and can override variables with the same name defined in the
project, group, or instance settings, or in the `.gitlab-ci.yml` file.

> [!warning]
> You should avoid overriding predefined variables in most cases, as it can cause the pipeline to behave unexpectedly.
