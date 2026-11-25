---
title: "CI/CD YAML syntax reference: start_in"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/yaml
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use CI/CD YAML syntax reference: start_in."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-yaml.md
  - by-subject/gitlab/ci/gitlab-ci-yaml-67.md
  - by-subject/gitlab/ci/gitlab-ci-yaml-69.md
---

# CI/CD YAML syntax reference

> Source: https://docs.gitlab.com/ci/yaml · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CI/CD YAML syntax reference: start_in.

## start_in

Use start_in to delay the execution of a job for a specified duration after the job is created.
You must configure when: delayed for the job.

Keyword type: Job keyword. You can use it only as part of a job.

Possible inputs: A period of time in seconds, minutes, or hours. Must be less than or equal to one week.
Examples of valid values:

- '5' (5 seconds)
- '10 seconds'
- '30 minutes'
- '1 hour'
- '1 day'

Example of start_in:

```yaml
deploy_production:
  stage: deploy
  script:
    - echo "Deploying to production"
  when: delayed
  start_in: 30 minutes
```

In this example, the deploy_production job starts 30 minutes after the previous stage completes.

Additional details:

- The timer starts when the job's stage begins, not when the previous job finishes.
- To manually start a delayed job immediately, select Play in the pipeline view.
- The minimum delay period is one second and the maximum delay is one week.
- start_in only works when when is set to delayed. If you use any other value for when, the configuration is invalid.
  If a job uses rules, start_in and when must be defined in the rules, not at the job level.
  Otherwise, you receive a validation error: config key may not be used with 'rules': start_in.
- start_in is not supported with workflow:rules, but does not cause any syntax violation.

Related topics:

- [Run a job after a delay](https://docs.gitlab.com/jobs/job_control.md#run-a-job-after-a-delay)

## variables

Use variables to define [CI/CD variables](by-subject/gitlab/ci/gitlab-ci-variables.md).

Variables can be defined in a CI/CD job, or as a top-level (global) keyword to define
default CI/CD variables for all jobs.

Additional details:

- All YAML-defined variables are also set to any linked [Docker service containers](https://docs.gitlab.com/services/_index.md).
- YAML-defined variables are meant for non-sensitive project configuration. Store sensitive information
  in [protected variables](by-subject/gitlab/ci/gitlab-ci-variables.md) or [CI/CD secrets](by-subject/gitlab/ci/gitlab-ci-secrets.md).
- [Manual pipeline variables](by-subject/gitlab/ci/gitlab-ci-variables.md)
  and [scheduled pipeline variables](https://docs.gitlab.com/pipelines/schedules.md#create-a-pipeline-schedule)
  are not passed to downstream pipelines by default. Use trigger:forward
  to forward these variables to downstream pipelines.

Related topics:

- [Predefined variables](https://docs.gitlab.com/variables/predefined_variables.md) are variables the runner
  automatically creates and makes available in the job.
- You can [configure runner behavior with variables](by-subject/gitlab/ci/gitlab-ci-runners-configure-runners.md).

## Job variables

You can use job variables in commands in the job's script, before_script, or after_script sections,
and also with some job keywords. Check the Supported values section of each job keyword
to see if it supports variables.

You cannot use job variables as values for global keywords like
[include](https://docs.gitlab.com/ci/includes.md#use-variables-with-include).

Supported values: Variable name and value pairs:

- The name can use only numbers, letters, and underscores (_). In some shells,
  the first character must be a letter.
- The value must be a string.

CI/CD variables [are supported](https://docs.gitlab.com/variables/where_variables_can_be_used.md#gitlab-ciyml-file).

Example of job variables:

```yaml
review_job:
  variables:
    DEPLOY_SITE: "https://dev.example.com/"
    REVIEW_PATH: "/review"
  script:
    - deploy-review-script --url $DEPLOY_SITE --path $REVIEW_PATH
```

In this example:

- review_job has DEPLOY_SITE and REVIEW_PATH job variables defined.
  Both job variables can be used in the script section.
