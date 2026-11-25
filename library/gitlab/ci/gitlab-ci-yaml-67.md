---
title: "CI/CD YAML syntax reference: when"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/yaml
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use CI/CD YAML syntax reference: when."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-yaml.md
  - by-subject/gitlab/ci/gitlab-ci-yaml-66.md
  - by-subject/gitlab/ci/gitlab-ci-yaml-68.md
---

# CI/CD YAML syntax reference

> Source: https://docs.gitlab.com/ci/yaml · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CI/CD YAML syntax reference: when.

## when

Use when to configure the conditions for when jobs run. If not defined in a job,
the default value is when: on_success.

Keyword type: Job keyword. You can use it as part of a job. when: always and when: never can also be used in workflow:rules.

Supported values:

- on_success (default): Run the job only when no jobs in earlier stages fail.
- on_failure: Run the job only when at least one job in an earlier stage fails.
- never: Don't run the job regardless of the status of jobs in earlier stages.
  Can only be used in a rules section or workflow: rules.
- always: Run the job regardless of the status of jobs in earlier stages.
- manual: Add the job to the pipeline as a [manual job](https://docs.gitlab.com/jobs/job_control.md#create-a-job-that-must-be-run-manually).
- delayed: Add the job to the pipeline as a [delayed job](https://docs.gitlab.com/jobs/job_control.md#run-a-job-after-a-delay).

Example of when:

```yaml
stages:
  - build
  - cleanup_build
  - test
  - deploy
  - cleanup

build_job:
  stage: build
  script:
    - make build

cleanup_build_job:
  stage: cleanup_build
  script:
    - cleanup build when failed
  when: on_failure

test_job:
  stage: test
  script:
    - make test

deploy_job:
  stage: deploy
  script:
    - make deploy
  when: manual
  environment: production

cleanup_job:
  stage: cleanup
  script:
    - cleanup after jobs
  when: always
```

In this example, the script:

1. Executes cleanup_build_job only when build_job fails.
1. Always executes cleanup_job as the last step in pipeline regardless of
   success or failure.
1. Executes deploy_job when you run it manually in the GitLab UI.

Additional details:

## when (cont. 1)

- When evaluating the status of jobs for on_success and on_failure:
  - Jobs with allow_failure: true in earlier stages are considered successful, even if they failed.
  - Skipped jobs in earlier stages, for example [manual jobs that have not been started](https://docs.gitlab.com/jobs/job_control.md#create-a-job-that-must-be-run-manually),
    are considered successful.
- The default value for allow_failure is true with when: manual. The default value
  changes to false with rules:when: manual.

Related topics:

- when can be used with rules for more dynamic job control.
- when can be used with workflow to control when a pipeline can start.

#### manual_confirmation

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/18906) in GitLab 17.1.
- Support for environment stop jobs [introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/479318) in GitLab 18.3.

Use manual_confirmation with when: manual to define a custom confirmation message for manual jobs.
If no manual job is defined with when: manual, this keyword has no effect.

Manual confirmation works with all manual jobs, including environment stop jobs that use
environment:action: stop.

Keyword type: Job keyword. You can use it only as part of a job.

Supported values:

- A string with the confirmation message.

Example of manual_confirmation:

```yaml
delete_job:
  stage: post-deployment
  script:
    - make delete
  when: manual
  manual_confirmation: 'Are you sure you want to delete this environment?'

stop_production:
  stage: cleanup
  script:
    - echo "Stopping production environment"
  environment:
    name: production
    action: stop
  when: manual
  manual_confirmation: "Are you sure you want to stop the production environment?"
```
