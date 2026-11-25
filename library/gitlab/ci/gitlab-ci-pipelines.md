---
title: "CI/CD pipelines"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/pipelines
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use CI/CD pipelines."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-pipelines-2.md
---

# CI/CD pipelines

> Source: https://docs.gitlab.com/ci/pipelines · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CI/CD pipelines.

- Tier: Free, Premium, Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

CI/CD pipelines are the fundamental component of GitLab CI/CD. Pipelines are configured
in a .gitlab-ci.yml file by using [YAML keywords](by-subject/gitlab/ci/gitlab-ci-yaml.md).

Pipelines can run automatically for specific events, like when pushing to a branch,
creating a merge request, or on a schedule. When needed, you can also run pipelines manually.

Pipelines are composed of:

- [Global YAML keywords](by-subject/gitlab/ci/gitlab-ci-yaml.md) that control the overall
  behavior of the project's pipelines.
- [Jobs](by-subject/gitlab/ci/gitlab-ci-jobs.md) that execute commands to accomplish a task. For example,
  a job could compile, test, or deploy code. Jobs run independently from each other,
  and are executed by [runners](by-subject/gitlab/ci/gitlab-ci-runners.md).
- Stages, which define how to group jobs together. Stages run in sequence, while the jobs
  in a stage run in parallel. For example, an early stage could have jobs that lint and compile
  code, while later stages could have jobs that test and deploy code. If all jobs in a stage succeed,
  the pipeline moves on to the next stage. If any job in a stage fails, the next stage
  is not (usually) executed and the pipeline ends early.

A small pipeline could consist of three stages, executed in the following order:

- A build stage, with a job called compile that compiles the project's code.
- A test stage, with two jobs called test1 and test2 that run various tests on the code.
  These tests would only run if the compile job completed successfully.
- A deploy stage, with a job called deploy-to-production. This job would only run
  if both jobs in the test stage started and completed successfully.

To get started with your first pipeline, see [Create and run your first GitLab CI/CD pipeline](https://docs.gitlab.com/quick_start/_index.md).

## Types of pipelines

Pipelines can be configured in many different ways:

- [Basic pipelines](https://docs.gitlab.com/ci/pipeline_architectures.md#basic-pipelines) run everything in each stage concurrently,
  followed by the next stage.
- [Pipelines that use the needs keyword](https://docs.gitlab.com/yaml/needs.md) run based on dependencies
  between jobs and can run more quickly than basic pipelines.
- [Branch pipelines](https://docs.gitlab.com/ci/pipeline_types.md#branch-pipeline) run every time you push a commit
  to a branch, with no configuration required.
- [Merge request pipelines](https://docs.gitlab.com/ci/merge_request_pipelines.md) run for merge
  requests only (rather than for every commit).
- [Merged results pipelines](https://docs.gitlab.com/ci/merged_results_pipelines.md)
  are merge request pipelines that act as though the changes from the source branch have
  already been merged into the target branch.
- [Merge trains](https://docs.gitlab.com/ci/merge_trains.md)
  use merged results pipelines to queue merges one after the other.
- [Workload pipelines](https://docs.gitlab.com/ci/pipeline_types.md#workload-pipeline) run on ephemeral Git
  references for on-demand pipeline execution without creating temporary branches.
- [Parent-child pipelines](https://docs.gitlab.com/ci/downstream_pipelines.md#parent-child-pipelines) break down complex pipelines
  into one parent pipeline that can trigger multiple child sub-pipelines, which all
  run in the same project and with the same SHA. This pipeline architecture is commonly used for mono-repos.
- [Multi-project pipelines](https://docs.gitlab.com/ci/downstream_pipelines.md#multi-project-pipelines) combine pipelines for different projects together.
