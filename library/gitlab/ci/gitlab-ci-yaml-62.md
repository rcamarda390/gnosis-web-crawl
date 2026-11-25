---
title: "CI/CD YAML syntax reference: stage"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/yaml
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use CI/CD YAML syntax reference: stage."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-yaml.md
  - by-subject/gitlab/ci/gitlab-ci-yaml-61.md
  - by-subject/gitlab/ci/gitlab-ci-yaml-63.md
---

# CI/CD YAML syntax reference

> Source: https://docs.gitlab.com/ci/yaml · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CI/CD YAML syntax reference: stage.

## stage

Use stage to define which stage a job runs in. Jobs in the same
stage can execute in parallel (see Additional details).

If stage is not defined, the job uses the test stage by default.

Keyword type: Job keyword. You can use it only as part of a job.

Supported values: A string, which can be a:

- Default stage.
- User-defined stages.

Example of stage:

```yaml
stages:
  - build
  - test
  - deploy

job1:
  stage: build
  script:
    - echo "This job compiles code."

job2:
  stage: test
  script:
    - echo "This job tests the compiled code. It runs when the build stage completes."

job3:
  script:
    - echo "This job also runs in the test stage."

job4:
  stage: deploy
  script:
    - echo "This job deploys the code. It runs when the test stage completes."
  environment: production
```

Additional details:

- The stage name must be 255 characters or fewer.
- Jobs can run in parallel if they run on different runners.
- If you have only one runner, jobs can run in parallel if the runner's
  [concurrent setting](https://docs.gitlab.com/runner/configuration/advanced-configuration/#the-global-section)
  is greater than 1.

#### stage: .pre

Use the .pre stage to make a job run at the start of a pipeline. By default, .pre is
the first stage in a pipeline. User-defined stages execute after .pre.
You do not have to define .pre in stages.

If a pipeline contains only jobs in the .pre or .post stages, it does not run.
There must be at least one other job in a different stage.

Keyword type: You can only use it with a job's stage keyword.

Example of stage: .pre:

```yaml
stages:
  - build
  - test

job1:
  stage: build
  script:
    - echo "This job runs in the build stage."

first-job:
  stage: .pre
  script:
    - echo "This job runs in the .pre stage, before all other stages."

job2:
  stage: test
  script:
    - echo "This job runs in the test stage."
```

Additional details:

## stage (cont. 1)

- If a pipeline has jobs with [needs: []](#needs) and jobs in the .pre stage, they will
  all start as soon as the pipeline is created. Jobs with needs: [] start immediately,
  ignoring any stage configuration.
- A [pipeline execution policy](https://docs.gitlab.com/user/application_security/policies/pipeline_execution_policies.md) can define a .pipeline-policy-pre stage which runs before .pre.

#### stage: .post

Use the .post stage to make a job run at the end of a pipeline. By default, .post
is the last stage in a pipeline. User-defined stages execute before .post.
You do not have to define .post in stages.

If a pipeline contains only jobs in the .pre or .post stages, it does not run.
There must be at least one other job in a different stage.

Keyword type: You can only use it with a job's stage keyword.

Example of stage: .post:

```yaml
stages:
  - build
  - test

job1:
  stage: build
  script:
    - echo "This job runs in the build stage."

last-job:
  stage: .post
  script:
    - echo "This job runs in the .post stage, after all other stages."

job2:
  stage: test
  script:
    - echo "This job runs in the test stage."
```

Additional details:

- A [pipeline execution policy](https://docs.gitlab.com/user/application_security/policies/pipeline_execution_policies.md) can define a .pipeline-policy-post stage which runs after .post.
