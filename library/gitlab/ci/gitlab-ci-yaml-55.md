---
title: "CI/CD YAML syntax reference: rules (cont. 13)"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/yaml
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use CI/CD YAML syntax reference: rules (cont. 13)."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-yaml.md
  - by-subject/gitlab/ci/gitlab-ci-yaml-54.md
  - by-subject/gitlab/ci/gitlab-ci-yaml-56.md
---

# CI/CD YAML syntax reference

> Source: https://docs.gitlab.com/ci/yaml · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CI/CD YAML syntax reference: rules (cont. 13).

## rules (cont. 13)

- on_success (default): Run the job only when no jobs in earlier stages fail.
- on_failure: Run the job only when at least one job in an earlier stage fails.
- never: Don't run the job regardless of the status of jobs in earlier stages.
- always: Run the job regardless of the status of jobs in earlier stages.
- manual: Add the job to the pipeline as a [manual job](https://docs.gitlab.com/jobs/job_control.md#create-a-job-that-must-be-run-manually).
  The default value for allow_failure changes to false.
- delayed: Add the job to the pipeline as a [delayed job](https://docs.gitlab.com/jobs/job_control.md#run-a-job-after-a-delay).

Example of rules:when:

```yaml
job1:
  rules:
    - if: $CI_COMMIT_REF_NAME == $CI_DEFAULT_BRANCH
    - if: $CI_COMMIT_REF_NAME =~ /feature/
      when: delayed
    - when: manual
  script:
    - echo
```

In this example, job1 is added to pipelines:

- For the default branch, with when: on_success which is the default behavior
  when when is not defined.
- For feature branches as a delayed job.
- In all other cases as a manual job.

Additional details:

- When evaluating the status of jobs for on_success and on_failure:
  - Jobs with allow_failure: true in earlier stages are considered successful, even if they failed.
  - Skipped jobs in earlier stages, for example [manual jobs that have not been started](https://docs.gitlab.com/jobs/job_control.md#create-a-job-that-must-be-run-manually),
    are considered successful.
- When using rules:when: manual to [add a manual job](https://docs.gitlab.com/jobs/job_control.md#create-a-job-that-must-be-run-manually):
  - allow_failure becomes false by default. This default is the opposite of
    using when: manual to add a manual job.
  - To achieve the same behavior as when: manual defined outside of rules, set rules: allow_failure to true.

#### rules:allow_failure

Use allow_failure: true in rules to allow a job to fail
without stopping the pipeline.

## rules (cont. 14)

You can also use allow_failure: true with a manual job. The pipeline continues
running without waiting for the result of the manual job. allow_failure: false
combined with when: manual in rules causes the pipeline to wait for the manual
job to run before continuing.

Keyword type: Job keyword. You can use it only as part of a job.

Supported values:

- true or false. Defaults to false if not defined.

Example of rules:allow_failure:

```yaml
job:
  script: echo "Hello, Rules!"
  rules:
    - if: $CI_MERGE_REQUEST_TARGET_BRANCH_NAME == $CI_DEFAULT_BRANCH
      when: manual
      allow_failure: true
```

If the rule matches, then the job is a manual job with allow_failure: true.

Additional details:

- The rule-level rules:allow_failure overrides the job-level allow_failure,
  and only applies when the specific rule triggers the job.

#### rules:needs

Use needs in rules to update a job's needs for specific conditions. When a condition matches a rule, the job's needs configuration is completely replaced with the needs in the rule.

Keyword type: Job-specific. You can use it only as part of a job.

Supported values:

- An array of job names as strings.
- A hash with a job name, optionally with additional attributes.
- An empty array ([]), to set the job needs to none when the specific condition is met.

Example of rules:needs:

```yaml
build-dev:
  stage: build
  rules:
    - if: $CI_COMMIT_BRANCH != $CI_DEFAULT_BRANCH
  script: echo "Feature branch, so building dev version..."

build-prod:
  stage: build
  rules:
    - if: $CI_COMMIT_BRANCH == $CI_DEFAULT_BRANCH
  script: echo "Default branch, so building prod version..."

tests:
  stage: test
  rules:
    - if: $CI_COMMIT_BRANCH != $CI_DEFAULT_BRANCH
      needs: ['build-dev']
    - if: $CI_COMMIT_BRANCH == $CI_DEFAULT_BRANCH
      needs: ['build-prod']
  script: echo "Running dev specs by default, or prod specs when default branch..."
```

In this example:
