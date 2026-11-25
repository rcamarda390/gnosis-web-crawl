---
title: "CI/CD YAML syntax reference: image (cont. 3)"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/yaml
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use CI/CD YAML syntax reference: image (cont. 3)."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-yaml.md
  - by-subject/gitlab/ci/gitlab-ci-yaml-33.md
  - by-subject/gitlab/ci/gitlab-ci-yaml-35.md
---

# CI/CD YAML syntax reference

> Source: https://docs.gitlab.com/ci/yaml · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CI/CD YAML syntax reference: image (cont. 3).

## image (cont. 3)

Example of image:kubernetes with both UID and GID:

```yaml
arm-sql-job:
  script: echo "Run sql tests"
  image:
    name: super/sql:experimental
    kubernetes:
      user: "1001:1001"
```

#### image:pull_policy

The pull policy that the runner uses to fetch the Docker image.

Keyword type: Job keyword. You can use it only as part of a job or in the default section.

Supported values:

- A single pull policy, or multiple pull policies in an array.
  Can be always, if-not-present, or never.

Examples of image:pull_policy:

```yaml
job1:
  script: echo "A single pull policy."
  image:
    name: ruby:3.0
    pull_policy: if-not-present

job2:
  script: echo "Multiple pull policies."
  image:
    name: ruby:3.0
    pull_policy: [always, if-not-present]
```

Additional details:

- If the runner does not support the defined pull policy, the job fails with an error similar to:
  ERROR: Job failed (system failure): the configured PullPolicies ([always]) are not allowed by AllowedPullPolicies ([never]).

Related topics:

- [Run your CI/CD jobs in Docker containers](https://docs.gitlab.com/docker/using_docker_images.md).
- [Configure how runners pull images](https://docs.gitlab.com/runner/executors/docker/#configure-how-runners-pull-images).
- [Set multiple pull policies](https://docs.gitlab.com/runner/executors/docker/#set-multiple-pull-policies).

## inputs

- [Introduced](https://gitlab.com/groups/gitlab-org/-/epics/17833) in GitLab 18.10.

Use inputs to define typed and validated inputs for a job. [Job inputs](https://docs.gitlab.com/jobs/job_inputs.md)
can be overridden when manually running or retrying a job.

Job inputs are parameters that provide type safety and validation. Unlike [CI/CD variables](by-subject/gitlab/ci/gitlab-ci-variables.md),
only inputs explicitly defined in the job can be specified when running or retrying the job.
All job input names must be predefined.

Reference job input values with the ${{ job.inputs.INPUT_NAME }} [Moa expression](https://docs.gitlab.com/functions/moa.md) syntax.

Keyword type: Job keyword. You can use it only as part of a job.

Supported values:

A hash of input names, where each input is configured with one or more subkeys:

- default (required)
- type
- options
- description
- regex

Example of inputs:

```yaml
test_job:
  inputs:
    test_suite:
      default: unit
      description: Which test suite to run
      options: [unit, integration, e2e]
    parallel_count:
      type: number
      default: 5
      description: Number of parallel test runners
    verbose:
      type: boolean
      default: false
      description: Enable verbose test output
  script:
    - 'echo "Running ${{ job.inputs.test_suite }} tests"'
    - 'if [ "${{ job.inputs.verbose }}" == "true" ]; then export TEST_VERBOSE=1; fi'
    - ./run_tests.sh --suite ${{ job.inputs.test_suite }} --parallel ${{ job.inputs.parallel_count }}
```

Additional details:

- Job inputs are validated when the job is created and when you try to retry a job with new input values.
  If validation fails, the job does not start.
- Job inputs are scoped to the job where they are defined and cannot be accessed by other jobs.
- For a complete list of keywords that support job inputs, see [where you can use job inputs](https://docs.gitlab.com/jobs/job_inputs.md#where-you-can-use-job-inputs).

#### inputs:default
