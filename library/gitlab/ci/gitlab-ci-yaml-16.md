---
title: "CI/CD YAML syntax reference: after_script (cont. 2)"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/yaml
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use CI/CD YAML syntax reference: after_script (cont. 2)."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-yaml.md
  - by-subject/gitlab/ci/gitlab-ci-yaml-15.md
  - by-subject/gitlab/ci/gitlab-ci-yaml-17.md
---

# CI/CD YAML syntax reference

> Source: https://docs.gitlab.com/ci/yaml · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CI/CD YAML syntax reference: after_script (cont. 2).

## after_script (cont. 2)

In the following example, the only files that are not included are those created or modified after the artifact or cache upload stages:

```yaml
job:
  script:
    - echo "main" > output.txt
    - build_something

  after_script:
    - echo "modified in after_script" >> output.txt  # This WILL be in the artifact
    - generate_test_report > report.html            # This WILL be in the artifact

  artifacts:
    paths:
      - output.txt
      - report.html

  cache:
    paths:
      - output.txt  # Will include the "modified in after_script" line
```

For more information, see [job execution flow](https://docs.gitlab.com/jobs/job_execution.md).

Related topics:

- [Use after_script with default](https://docs.gitlab.com/ci/script.md#set-a-default-before_script-or-after_script-for-all-jobs)
  to define a default array of commands that should run after all jobs.
- You can configure a job to [skip after_script commands if the job is canceled](https://docs.gitlab.com/ci/script.md#skip-after_script-commands-if-a-job-is-canceled).
- You can [ignore non-zero exit codes](https://docs.gitlab.com/ci/script.md#ignore-non-zero-exit-codes).
- [Use color codes with after_script](https://docs.gitlab.com/ci/script.md#add-color-codes-to-script-output)
  to make job logs easier to review.
- [Create custom collapsible sections](https://docs.gitlab.com/jobs/job_logs.md#create-custom-collapsible-sections)
  to simplify job log output.
- You can [ignore errors in after_script](by-subject/gitlab/ci/gitlab-ci-runners-configure-runners.md).

## allow_failure

Use allow_failure to determine whether a pipeline should continue running when a job fails.

- To let the pipeline continue running subsequent jobs, use allow_failure: true.
- To stop the pipeline from running subsequent jobs, use allow_failure: false.

When jobs are allowed to fail (allow_failure: true) an orange warning 
indicates that a job failed. However, the pipeline is successful and the associated commit
is marked as passed with no warnings.

This same warning is displayed when:

- All other jobs in the stage are successful.
- All other jobs in the pipeline are successful.

The default value for allow_failure is:

- true for [manual jobs](https://docs.gitlab.com/jobs/job_control.md#create-a-job-that-must-be-run-manually).
- false for jobs that use when: manual inside rules.
- false in all other cases.

Keyword type: Job keyword. You can use it only as part of a job.

Supported values:

- true or false.

Example of allow_failure:

```yaml
job1:
  stage: test
  script:
    - execute_script_1

job2:
  stage: test
  script:
    - execute_script_2
  allow_failure: true

job3:
  stage: deploy
  script:
    - deploy_to_staging
  environment: staging
```

In this example, job1 and job2 run in parallel:

- If job1 fails, jobs in the deploy stage do not start.
- If job2 fails, jobs in the deploy stage can still start.

Additional details:

- You can use allow_failure as a subkey of rules.
- If allow_failure: true is set, the job is always considered successful, and later jobs with when: on_failure don't start if this job fails.
- You can use allow_failure: false with a manual job to create a [blocking manual job](https://docs.gitlab.com/jobs/job_control.md#types-of-manual-jobs).
  A blocked pipeline does not run any jobs in later stages until the manual job
  is started and completes successfully.

#### allow_failure:exit_codes

## allow_failure (cont. 1)

Use allow_failure:exit_codes to control when a job should be
allowed to fail. The job is allow_failure: true for any of the listed exit codes,
and allow_failure false for any other exit code.

Keyword type: Job keyword. You can use it only as part of a job.

Supported values:

- A single exit code.
- An array of exit codes.

Example of allow_failure:

```yaml
test_job_1:
  script:
    - echo "Run a script that results in exit code 1. This job fails."
    - exit 1
  allow_failure:
    exit_codes: 137

test_job_2:
  script:
    - echo "Run a script that results in exit code 137. This job is allowed to fail."
    - exit 137
  allow_failure:
    exit_codes:
      - 137
      - 255
```
