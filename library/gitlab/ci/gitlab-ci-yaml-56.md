---
title: "CI/CD YAML syntax reference: rules (cont. 15)"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/yaml
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use CI/CD YAML syntax reference: rules (cont. 15)."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-yaml.md
  - by-subject/gitlab/ci/gitlab-ci-yaml-55.md
  - by-subject/gitlab/ci/gitlab-ci-yaml-57.md
---

# CI/CD YAML syntax reference

> Source: https://docs.gitlab.com/ci/yaml · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CI/CD YAML syntax reference: rules (cont. 15).

## rules (cont. 15)

- If the pipeline runs on a branch that is not the default branch, and therefore the rule matches the first condition, the specs job needs the build-dev job.
- If the pipeline runs on the default branch, and therefore the rule matches the second condition, the specs job needs the build-prod job.

Additional details:

- needs in rules override any needs defined at the job-level. When overridden, the behavior is same as job-level needs.
- needs in rules can accept artifacts and optional.

#### rules:variables

Use variables in rules to define variables for specific conditions.

Keyword type: Job-specific. You can use it only as part of a job.

Supported values:

- A hash of variables in the format VARIABLE-NAME: value.

Example of rules:variables:

```yaml
job:
  variables:
    DEPLOY_VARIABLE: "default-deploy"
  rules:
    - if: $CI_COMMIT_REF_NAME == $CI_DEFAULT_BRANCH
      variables:                              # Override DEPLOY_VARIABLE defined
        DEPLOY_VARIABLE: "deploy-production"  # at the job level.
    - if: $CI_COMMIT_REF_NAME =~ /feature/
      variables:
        IS_A_FEATURE: "true"                  # Define a new variable.
  script:
    - echo "Run script with $DEPLOY_VARIABLE as an argument"
    - echo "Run another script if $IS_A_FEATURE exists"
```

#### rules:interruptible

Use interruptible in rules to update a job's interruptible value for specific conditions.

Keyword type: Job-specific. You can use it only as part of a job.

Supported values:

- true or false.

Example of rules:interruptible:

```yaml
job:
  script: echo "Hello, Rules!"
  interruptible: true
  rules:
    - if: $CI_COMMIT_REF_NAME == $CI_DEFAULT_BRANCH
      interruptible: false  # Override interruptible defined at the job level.
    - when: on_success
```

Additional details:

## rules (cont. 16)

- The rule-level rules:interruptible overrides the job-level interruptible,
  and only applies when the specific rule triggers the job.

## run

- Status: Experiment

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/440487) in GitLab 17.3 [with a feature flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named pipeline_run_keyword. Disabled by default. Requires GitLab Runner 17.1.
- Feature flag pipeline_run_keyword [removed](https://gitlab.com/gitlab-org/gitlab/-/issues/471925) in GitLab 17.5.

> [!note]
> This feature is available for testing, but not ready for production use.

Use run to define a series of [steps](https://docs.gitlab.com/functions/_index.md) to be executed in a job. Each step can be either a script or a predefined step.

You can also provide optional environment variables and inputs.

Keyword type: Job keyword. You can use it only as part of a job.

Supported values:

- An array of hashes, where each hash represents a step with the following possible keys:
  - name: A string representing the name of the step.
  - script: A string containing shell commands to execute.
  - step: A string identifying a predefined step to run.
  - env: Optional. A hash of environment variables specific to this step.
  - inputs: Optional. A hash of input parameters for predefined steps.

Each array entry must have a name, and one script or step (but not both).

Example of run:

``` yaml
job:
  run:
    - name: 'hello_steps'
      script: 'echo "hello from step1"'
    - name: 'bye_steps'
      step: gitlab.com/gitlab-org/ci-cd/runner-tools/echo-step@main
      inputs:
        echo: 'bye steps!'
      env:
        var1: 'value 1'
```

In this example, the job has two steps:

- hello_steps runs the echo shell command.
- bye_steps uses a predefined step with an environment variable and an input parameter.

Additional details:

## run (cont. 1)

- A step can have either a script or a step key, but not both.
- A run configuration cannot be used together with existing script, after_script or before_script keywords.
- Multi-line scripts can be defined using [YAML block scalar syntax](https://docs.gitlab.com/ci/script.md#split-long-commands).
