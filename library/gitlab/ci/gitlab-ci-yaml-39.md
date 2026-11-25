---
title: "CI/CD YAML syntax reference: needs (cont. 4)"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/yaml
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use CI/CD YAML syntax reference: needs (cont. 4)."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-yaml.md
  - by-subject/gitlab/ci/gitlab-ci-yaml-38.md
  - by-subject/gitlab/ci/gitlab-ci-yaml-40.md
---

# CI/CD YAML syntax reference

> Source: https://docs.gitlab.com/ci/yaml · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CI/CD YAML syntax reference: needs (cont. 4).

## needs (cont. 4)

A [child pipeline](https://docs.gitlab.com/pipelines/downstream_pipelines.md#parent-child-pipelines) can download artifacts from a
successfully finished job. The job can be in its parent pipeline or another child pipeline in the same hierarchy.

Keyword type: Job keyword. You can use it only as part of a job.

Supported values:

- needs:pipeline: A pipeline ID. Must be a pipeline present in the same parent-child pipeline hierarchy.
- job: The job to download artifacts from.
- optional: Use with needs:optional to need a job that sometimes
  does not exist in the parent pipeline.

Example of needs:pipeline:job:

- Parent pipeline (.gitlab-ci.yml):

  ```yaml
  stages:
    - build
    - test

  create-artifact:
    stage: build
    script: echo "sample artifact" > artifact.txt
    artifacts:
      paths: [artifact.txt]

  child-pipeline:
    stage: test
    trigger:
      include: child.yml
      strategy: mirror
    variables:
      PARENT_PIPELINE_ID: $CI_PIPELINE_ID
  ```

- Child pipeline (child.yml):

  ```yaml
  use-artifact:
    script: cat artifact.txt
    needs:
      - pipeline: $PARENT_PIPELINE_ID
        job: create-artifact
  ```

In this example, the create-artifact job in the parent pipeline creates some artifacts.
The child-pipeline job triggers a child pipeline, and passes the CI_PIPELINE_ID
variable to the child pipeline as a new PARENT_PIPELINE_ID variable. The child pipeline
can use that variable in needs:pipeline to download artifacts from the parent pipeline.
Having the create-artifact and child-pipeline jobs in subsequent stages ensures that
the use-artifact job only executes when create-artifact has successfully finished.

Additional details:

## needs (cont. 5)

- The pipeline attribute does not accept the current pipeline ID ($CI_PIPELINE_ID).
  To download artifacts from a job in the current pipeline, use needs:artifacts.
- You cannot use needs:pipeline:job in a trigger job, or to fetch artifacts
  from a [multi-project pipeline](https://docs.gitlab.com/pipelines/downstream_pipelines.md#multi-project-pipelines).
  To fetch artifacts from a multi-project pipeline use needs:project.
- The job listed in needs:pipeline:job must complete with a status of success
  or the artifacts can't be fetched. [Issue 367229](https://gitlab.com/gitlab-org/gitlab/-/issues/367229)
  proposes to allow fetching artifacts from any job with artifacts.

#### needs:optional

To need a job that sometimes does not exist in the pipeline, add optional: true
to the needs configuration. If not defined, optional: false is the default.
You can use optional: true with needs:pipeline:job to need
a job that sometimes does not exist in a parent or another child pipeline.

Jobs that use rules, [only, or except](https://docs.gitlab.com/ci/deprecated_keywords.md#only--except) and that are added with include
might not always be added to a pipeline. GitLab checks the needs relationships before starting a pipeline:

- If the needs entry has optional: true and the needed job is present in the pipeline,
  the job waits for it to complete before starting.
- If the needed job is not present, the job can start when all other needs requirements are met.
- If the needs section contains only optional jobs, and none are added to the pipeline,
  the job starts immediately (the same as an empty needs entry: needs: []).
- If a needed job has optional: false, but it was not added to the pipeline, the
  pipeline fails to start with an error similar to: 'job1' job needs 'job2' job, but it was not added to the pipeline.

Keyword type: Job keyword. You can use it only as part of a job.

Example of needs:optional:
