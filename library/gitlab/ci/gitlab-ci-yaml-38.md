---
title: "CI/CD YAML syntax reference: needs (cont. 2)"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/yaml
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use CI/CD YAML syntax reference: needs (cont. 2)."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-yaml.md
  - by-subject/gitlab/ci/gitlab-ci-yaml-37.md
  - by-subject/gitlab/ci/gitlab-ci-yaml-39.md
---

# CI/CD YAML syntax reference

> Source: https://docs.gitlab.com/ci/yaml · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CI/CD YAML syntax reference: needs (cont. 2).

## needs (cont. 2)

Example of needs:artifacts:

```yaml
test-job1:
  stage: test
  needs:
    - job: build_job1
      artifacts: true

test-job2:
  stage: test
  needs:
    - job: build_job2
      artifacts: false

test-job3:
  needs:
    - job: build_job1
      artifacts: true
    - job: build_job2
    - build_job3
```

In this example:

- The test-job1 job downloads the build_job1 artifacts
- The test-job2 job does not download the build_job2 artifacts.
- The test-job3 job downloads the artifacts from all three build_jobs, because
  artifacts is true, or defaults to true, for all three needed jobs.

Additional details:

- You should not combine needs with dependencies in the same job.

#### needs:project

- Tier: Premium, Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

Use needs:project to download artifacts from up to five jobs in other pipelines.
The artifacts are downloaded from the latest successful specified job for the specified ref.
To specify multiple jobs, add each as separate array items under the needs keyword.

If there is a pipeline running for the ref, a job with needs:project
does not wait for the pipeline to complete. Instead, the artifacts are downloaded
from the latest successful run of the specified job.

needs:project must be used with job, ref, and artifacts.

Keyword type: Job keyword. You can use it only as part of a job.

Supported values:

- needs:project: A full project path, including namespace and group.
- job: The job to download artifacts from.
- ref: The ref to download artifacts from.
- artifacts: Must be true to download artifacts.

Examples of needs:project:

```yaml
build_job:
  stage: build
  script:
    - ls -lhR
  needs:
    - project: namespace/group/project-name
      job: build-1
      ref: main
      artifacts: true
    - project: namespace/group/project-name-2
      job: build-2
      ref: main
      artifacts: true
```

## needs (cont. 3)

In this example, build_job downloads the artifacts from the latest successful build-1 and build-2 jobs
on the main branches in the group/project-name and group/project-name-2 projects.

You can use [CI/CD variables](https://docs.gitlab.com/variables/where_variables_can_be_used.md#gitlab-ciyml-file) in needs:project, for example:

```yaml
build_job:
  stage: build
  script:
    - ls -lhR
  needs:
    - project: $CI_PROJECT_PATH
      job: $DEPENDENCY_JOB_NAME
      ref: $ARTIFACTS_DOWNLOAD_REF
      artifacts: true
```

Additional details:

- To download artifacts from a different pipeline in the current project, set project
  to be the same as the current project, but use a different ref than the current pipeline.
  Concurrent pipelines running on the same ref could override the artifacts.
- The user running the pipeline must have the Reporter, Developer, Maintainer, or Owner role for the group or project,
  or the group/project must have public visibility.
- You can't use needs:project in the same job as trigger.
- When using needs:project to download artifacts from another pipeline, the job does not wait for
  the needed job to complete. [Using needs to wait for jobs to complete](https://docs.gitlab.com/ci/needs.md)
  is limited to jobs in the same pipeline. Make sure that the needed job in the other
  pipeline completes before the job that needs it tries to download the artifacts.
- You can't download artifacts from jobs that run in parallel.
- Support [CI/CD variables](by-subject/gitlab/ci/gitlab-ci-variables.md) in project, job, and ref.

Related topics:

- To download artifacts between [parent-child pipelines](https://docs.gitlab.com/pipelines/downstream_pipelines.md#parent-child-pipelines),
  use needs:pipeline:job.

#### needs:pipeline:job

- optional option [introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/349538) in GitLab 19.5.
