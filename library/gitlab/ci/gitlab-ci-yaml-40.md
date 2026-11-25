---
title: "CI/CD YAML syntax reference: needs (cont. 6)"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/yaml
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use CI/CD YAML syntax reference: needs (cont. 6)."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-yaml.md
  - by-subject/gitlab/ci/gitlab-ci-yaml-39.md
  - by-subject/gitlab/ci/gitlab-ci-yaml-41.md
---

# CI/CD YAML syntax reference

> Source: https://docs.gitlab.com/ci/yaml · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CI/CD YAML syntax reference: needs (cont. 6).

## needs (cont. 6)

```yaml
build-job:
  stage: build

test-job1:
  stage: test

test-job2:
  stage: test
  rules:
    - if: $CI_COMMIT_BRANCH == $CI_DEFAULT_BRANCH

deploy-job:
  stage: deploy
  needs:
    - job: test-job2
      optional: true
    - job: test-job1
  environment: production

review-job:
  stage: deploy
  needs:
    - job: test-job2
      optional: true
  environment: review
```

In this example:

- build-job, test-job1, and test-job2 start in stage order.
- When the branch is the default branch, test-job2 is added to the pipeline, so:
  - deploy-job waits for both test-job1 and test-job2 to complete.
  - review-job waits for test-job2 to complete.
- When the branch is not the default branch, test-job2 is not added to the pipeline, so:
  - deploy-job waits for only test-job1 to complete, and does not wait for the missing test-job2.
  - review-job has no other needed jobs and starts immediately (at the same time as build-job),
    like needs: [].

Additional details:

- You cannot use needs:optional with needs:parallel:matrix.

#### needs:pipeline

You can mirror the pipeline status from an upstream pipeline to a job by
using the needs:pipeline keyword. The latest pipeline status from the default branch is
replicated to the job.

Keyword type: Job keyword. You can use it only as part of a job.

Supported values:

- A full project path, including namespace and group. If the
  project is in the same group or namespace, you can omit them from the project
  keyword. For example: project: group/project-name or project: project-name.

Example of needs:pipeline:

```yaml
upstream_status:
  stage: test
  needs:
    pipeline: other/project
```

Additional details:

- If you add the job keyword to needs:pipeline, the job no longer mirrors the
  pipeline status. The behavior changes to needs:pipeline:job.

#### needs:parallel:matrix

## needs (cont. 7)

Jobs can use parallel:matrix to run a job multiple times in parallel in a single pipeline.
Each instance of the job uses different variable values.

Use needs:parallel:matrix to execute jobs out-of-order depending on parallelized jobs.

Keyword type: Job keyword. You can use it only as part of a job. Must be used with needs:job.

Supported values: An array of hashes of matrix identifiers:

- The identifiers and values must be selected from the identifiers and values defined in the parallel:matrix job.
- You can use [matrix expressions](https://docs.gitlab.com/ci/matrix_expressions.md).

Example of needs:parallel:matrix:

```yaml
linux:build:
  stage: build
  script: echo "Building linux..."
  parallel:
    matrix:
      - PROVIDER: aws
        STACK:
          - monitoring
          - app1
          - app2

linux:rspec:
  stage: test
  needs:
    - job: linux:build
      parallel:
        matrix:
          - PROVIDER: aws
            STACK: app1
  script: echo "Running rspec on linux..."
```

The previous example generates the following jobs:

```plaintext
linux:build: [aws, monitoring]
linux:build: [aws, app1]
linux:build: [aws, app2]
linux:rspec
```

The linux:rspec job runs as soon as the linux:build: [aws, app1] job finishes.

Additional details:

- You cannot use needs:parallel:matrix with needs:optional.
- The order of the matrix identifiers in needs:parallel:matrix must match the order
  of the matrix variables in the needed job. For example, reversing the order of
  the variables in the linux:rspec job in the previous example would be invalid:

  ```yaml
  linux:rspec:
    stage: test
    needs:
      - job: linux:build
        parallel:
          matrix:
            - STACK: app1        # The variable order does not match `linux:build` and is invalid.
              PROVIDER: aws
    script: echo "Running rspec on linux..."
  ```

Related topics:

## needs (cont. 8)

- [Specify a parallelized job using needs with multiple parallelized jobs](https://docs.gitlab.com/jobs/job_control.md#specify-a-parallelized-job-using-needs-with-multiple-parallelized-jobs).
- [Matrix expressions in needs:parallel:matrix](https://docs.gitlab.com/ci/matrix_expressions.md#matrix-expressions-in-needsparallelmatrix).
