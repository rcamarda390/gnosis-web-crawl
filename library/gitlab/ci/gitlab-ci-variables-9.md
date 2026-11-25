---
title: "CI/CD variables: Exporting variables"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/variables
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use CI/CD variables: Exporting variables."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-variables.md
  - by-subject/gitlab/ci/gitlab-ci-variables-8.md
---

# CI/CD variables

> Source: https://docs.gitlab.com/ci/variables · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CI/CD variables: Exporting variables.

## Exporting variables

Scripts executed in separate shell contexts do not share exports, aliases,
local function definitions, or any other local shell updates.

This means that if a job fails, variables created by user-defined scripts are not
exported.

When runners execute jobs defined in .gitlab-ci.yml:

- Scripts specified in before_script and the main script are executed together in
  a single shell context, and are concatenated.
- Scripts specified in after_script run in a shell context completely separate to
  the before_script and the specified scripts.

Regardless of the shell the scripts are executed in, the runner output includes:

- Predefined variables.
- Variables defined in:
  - Instance, group, or project CI/CD settings.
  - The .gitlab-ci.yml file in the variables: section.
  - The .gitlab-ci.yml file in the secrets: section.
  - The config.toml.

The runner cannot handle manual exports, shell aliases, and functions executed in the body of the script, like export MY_VARIABLE=1.

For example, in the following .gitlab-ci.yml file, the following scripts are defined:

```yaml
job:
 variables:
   JOB_DEFINED_VARIABLE: "job variable"
 before_script:
   - echo "This is the 'before_script' script"
   - export MY_VARIABLE="variable"
 script:
   - echo "This is the 'script' script"
   - echo "JOB_DEFINED_VARIABLE's value is ${JOB_DEFINED_VARIABLE}"
   - echo "CI_COMMIT_SHA's value is ${CI_COMMIT_SHA}"
   - echo "MY_VARIABLE's value is ${MY_VARIABLE}"
 after_script:
   - echo "JOB_DEFINED_VARIABLE's value is ${JOB_DEFINED_VARIABLE}"
   - echo "CI_COMMIT_SHA's value is ${CI_COMMIT_SHA}"
   - echo "MY_VARIABLE's value is ${MY_VARIABLE}"
```

When the runner executes the job:

## Exporting variables (cont. 1)

1. before_script is executed:
   1. Prints to the output.
   1. Defines the variable for MY_VARIABLE.
1. script is executed:
   1. Prints to the output.
   1. Prints the value of JOB_DEFINED_VARIABLE.
   1. Prints the value of CI_COMMIT_SHA.
   1. Prints the value of MY_VARIABLE.
1. after_script is executed in a new, separate shell context:
   1. Prints to the output.
   1. Prints the value of JOB_DEFINED_VARIABLE.
   1. Prints the value of CI_COMMIT_SHA.
   1. Prints an empty value of MY_VARIABLE. The variable value cannot be detected because after_script is in a separate shell context to before_script.

## Related topics

- You can configure [Auto DevOps](https://docs.gitlab.com/topics/autodevops/_index.md) to pass CI/CD variables
  to a running application. To make a CI/CD variable available as an environment variable in the running application's container,
  [prefix the variable key](https://docs.gitlab.com/topics/autodevops/cicd_variables.md#configure-application-secret-variables)
  with K8S_SECRET_.

- The [Managing the Complex Configuration Data Management Monster Using GitLab](https://www.youtube.com/watch?v=v4ZOJ96hAck)
  video is a walkthrough of the [Complex Configuration Data Monorepo](https://gitlab.com/guided-explorations/cfg-data/complex-config-data-using-ci-variables/config-data-top-scope/config-data-subscope/config-data-monorepo)
  working example project. It explains how multiple levels of group CI/CD variables
  can be combined with environment-scoped project variables for complex configuration
  of application builds or deployments.

  The example can be copied to your own group or instance for testing. More details
  on what other GitLab CI patterns are demonstrated are available at the project page.

- You can [pass CI/CD variables to downstream pipelines](https://docs.gitlab.com/pipelines/downstream_pipelines.md#pass-cicd-variables-to-a-downstream-pipeline).
  Use [trigger:forward keyword](by-subject/gitlab/ci/gitlab-ci-yaml.md) to specify what type of variables
  to pass to the downstream pipeline.
