---
title: "CI/CD YAML syntax reference: parallel"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/yaml
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use CI/CD YAML syntax reference: parallel."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-yaml.md
  - by-subject/gitlab/ci/gitlab-ci-yaml-42.md
  - by-subject/gitlab/ci/gitlab-ci-yaml-44.md
---

# CI/CD YAML syntax reference

> Source: https://docs.gitlab.com/ci/yaml · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CI/CD YAML syntax reference: parallel.

## parallel

Use parallel to run a job multiple times in parallel in a single pipeline.

Multiple runners must exist, or a single runner must be configured to run multiple jobs concurrently.

Parallel jobs are named sequentially from job_name 1/N to job_name N/N.

Keyword type: Job keyword. You can use it only as part of a job.

Supported values:

- A numeric value from 1 to 200.

Example of parallel:

```yaml
test:
  script: rspec
  parallel: 5
```

This example creates 5 jobs that run in parallel, named test 1/5 to test 5/5.

Additional details:

- Every parallel job has a CI_NODE_INDEX and CI_NODE_TOTAL
  [predefined CI/CD variable](by-subject/gitlab/ci/gitlab-ci-variables.md) set.
- A pipeline with jobs that use parallel might:
  - Create more jobs running in parallel than available runners. Excess jobs are queued
    and marked pending while waiting for an available runner.
  - Fail with a job_activity_limit_exceeded error if creating the pipeline would cause
    the total number of jobs across all active pipelines to [exceed the instance limit](https://docs.gitlab.com/administration/cicd/limits.md#number-of-jobs-in-active-pipelines).

Related topics:

- [Parallelize large jobs](https://docs.gitlab.com/jobs/job_control.md#parallelize-large-jobs).

#### parallel:matrix

Use parallel:matrix to run a job multiple times in parallel in a single pipeline,
but with different variable values for each instance of the job.

Multiple runners must exist, or a single runner must be configured to run multiple jobs concurrently.

Keyword type: Job keyword. You can use it only as part of a job.

Supported values: An array of hashes of variables:

- The matrix identifiers, which become the variable names, can use only numbers, letters, and underscores (_).
- The values must be either a string, or an array of strings.
- The number of permutations cannot exceed 200.

Example of parallel:matrix:

## parallel (cont. 1)

```yaml
deploystacks:
  stage: deploy
  script:
    - bin/deploy
  parallel:
    matrix:
      - PROVIDER: aws
        STACK:
          - monitoring
          - app1
          - app2
      - PROVIDER: [gcp, vultr]
        STACK: [data, processing]
  environment: $PROVIDER/$STACK
```

The example generates 7 parallel deploystacks jobs, each with different values
for PROVIDER and STACK:

- deploystacks: [aws, monitoring]
- deploystacks: [aws, app1]
- deploystacks: [aws, app2]
- deploystacks: [gcp, data]
- deploystacks: [gcp, processing]
- deploystacks: [vultr, data]
- deploystacks: [vultr, processing]

Additional details:

- parallel:matrix jobs add the matrix values to the job names to differentiate
  the jobs from each other. However, long values can cause job names to exceed the
  255-character limit. For more information, see [epic 11791](https://gitlab.com/groups/gitlab-org/-/work_items/11791).
- Matrix variable values are available as CI/CD variables in rules:if expressions.
  For more information, see [Use matrix variables in rules:if](https://docs.gitlab.com/jobs/job_control.md#use-matrix-variables-in-rulesif).
- You cannot create multiple matrix configurations with the same values but different names.
  Job names are generated from the matrix values, not the names, so matrix entries
  with identical values generate identical job names that overwrite each other.

  For example, this test configuration would try to create two series of identical jobs,
  but the OS2 versions overwrite the OS versions:

  ```yaml
  test:
    parallel:
      matrix:
        - OS: [ubuntu]
          PROVIDER: [aws, gcp]
        - OS2: [ubuntu]
          PROVIDER: [aws, gcp]
  ```

Related topics:
