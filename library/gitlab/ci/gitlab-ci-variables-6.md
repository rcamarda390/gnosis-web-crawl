---
title: "CI/CD variables: CI/CD variable precedence"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/variables
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use CI/CD variables: CI/CD variable precedence."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-variables.md
  - by-subject/gitlab/ci/gitlab-ci-variables-5.md
  - by-subject/gitlab/ci/gitlab-ci-variables-7.md
---

# CI/CD variables

> Source: https://docs.gitlab.com/ci/variables · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CI/CD variables: CI/CD variable precedence.

## CI/CD variable precedence

You can define CI/CD variables with the same name in more than one place.
When a job runs, GitLab uses the value from the source with the highest precedence.
The highest-precedence value that exists overrides all lower-precedence values.

From highest to lowest, the order of precedence is:

## CI/CD variable precedence (cont. 1)

1. Variables defined in a
   [pipeline execution policy](https://docs.gitlab.com/user/application_security/policies/pipeline_execution_policies.md#cicd-variables)
   or a [scan execution policy](https://docs.gitlab.com/user/application_security/policies/scan_execution_policies.md).
   These variables apply only to the jobs a policy adds to a pipeline, not to the other jobs in the
   pipeline.
1. Manual job variables, set when you run a manual job.
1. Pipeline variables, from:
   - The page
   - A pipeline schedule
   - The pipelines API
   - The triggers API
   - The ci.variable push option
   - An upstream pipeline
1. Project variables.
1. Group variables. If the same variable name exists in a group and its subgroups,
   the job uses the value from the closest subgroup. For example, if you have
   Group > Subgroup 1 > Subgroup 2 > Project, the variable defined in Subgroup 2 takes precedence.
1. Instance variables.
1. Variables from [dotenv reports](https://docs.gitlab.com/ci/dotenv_variables.md#pass-variables-to-later-jobs) in jobs
   listed in dependencies or needs.
1. Variables in the .gitlab-ci.yml file, from highest to lowest precedence:
   1. [rules:variables](by-subject/gitlab/ci/gitlab-ci-yaml.md) in the job.
   1. variables in the job.
   1. [workflow:rules:variables](by-subject/gitlab/ci/gitlab-ci-yaml.md).
   1. [Default variables](by-subject/gitlab/ci/gitlab-ci-yaml.md) at the top level of the file.
1. [Deployment variables](https://docs.gitlab.com/ci/predefined_variables.md#deployment-variables).
1. [Predefined variables](https://docs.gitlab.com/ci/predefined_variables.md). Not all predefined variables have the lowest
   precedence. You cannot override CI_ENVIRONMENT_ID, CI_ENVIRONMENT_SLUG, CI_ENVIRONMENT_URL,
   or CI_PAGES_URL.

For example, your project has a DEPLOY_TARGET project variable set to production, and this
.gitlab-ci.yml file:

```yaml
variables:
  DEPLOY_TARGET: "staging"

deploy:
  variables:
    DEPLOY_TARGET: "review"
  script:
    - echo "Deploying to $DEPLOY_TARGET"
```

## CI/CD variable precedence (cont. 2)

In this example:

- The deploy job prints Deploying to production, because a project variable outranks both
  values set in the .gitlab-ci.yml file.
- Without the project variable, the job prints Deploying to review, because a variable defined
  in a job outranks a default variable.
- If you run the pipeline manually and set DEPLOY_TARGET to canary, the job prints
  Deploying to canary, because a pipeline variable outranks a project variable.

Additional details:

- Values from [secrets](by-subject/gitlab/ci/gitlab-ci-yaml.md) are not part of this order of precedence.
  The runner retrieves them from the external secrets manager when the job runs.

- [Inputs](by-subject/gitlab/ci/gitlab-ci-inputs.md) are not CI/CD variables and take no part in this order of precedence.
  GitLab replaces inputs with their values when the pipeline is created, so a project, group, or
  instance variable cannot change an input value.
