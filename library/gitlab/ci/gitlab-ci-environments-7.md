---
title: "Environments: Run a pipeline job when environment is stopped"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/environments
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Environments: Run a pipeline job when environment is stopped."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-environments.md
  - by-subject/gitlab/ci/gitlab-ci-environments-6.md
  - by-subject/gitlab/ci/gitlab-ci-environments-8.md
---

# Environments

> Source: https://docs.gitlab.com/ci/environments · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Environments: Run a pipeline job when environment is stopped.

## Run a pipeline job when environment is stopped

- Feature flag environment_stop_actions_include_all_finished_deployments [introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/435128) in GitLab 16.9. Disabled by default.
- Feature flag environment_stop_actions_include_all_finished_deployments [removed](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/150932) in GitLab 17.0.

You can define a stop job for the environment with an [on_stop action](by-subject/gitlab/ci/gitlab-ci-yaml.md) in the environment's deploy job.

The stop jobs of finished deployments in the latest finished pipeline are run when an environment is stopped. A deployment or pipeline is finished if it has the successful, canceled, or failed status.

Prerequisites:

- Both the deploy and stop jobs must have the same rules or only/except configuration.
- The stop job must have the following keywords defined:
  - when, defined at either:
    - [The job level](by-subject/gitlab/ci/gitlab-ci-yaml.md).
    - [In a rules clause](by-subject/gitlab/ci/gitlab-ci-yaml.md). If you use rules and when: manual, you should
      also set [allow_failure: true](by-subject/gitlab/ci/gitlab-ci-yaml.md) so the pipeline can complete
      even if the job doesn't run.
  - environment:name
  - environment:action

In the following example:

- A review_app job calls a stop_review_app job after the first job is finished.
- The stop_review_app is triggered based on what is defined under when. In this
  case, it is set to manual, so it needs a
  [manual action](https://docs.gitlab.com/jobs/job_control.md#create-a-job-that-must-be-run-manually)
  from the GitLab UI to run.
- The GIT_STRATEGY is set to none. If the stop_review_app job is
  automatically triggered,
  the runner doesn't try to check out the code after the branch is deleted.

## Run a pipeline job when environment is stopped (cont. 1)

```yaml
review_app:
  stage: deploy
  script: make deploy-app
  environment:
    name: review/$CI_COMMIT_REF_SLUG
    url: https://$CI_ENVIRONMENT_SLUG.example.com
    on_stop: stop_review_app

stop_review_app:
  stage: deploy
  variables:
    GIT_STRATEGY: none
  script: make delete-app
  when: manual
  environment:
    name: review/$CI_COMMIT_REF_SLUG
    action: stop
```

## Multiple stop actions for an environment

To configure multiple parallel stop actions on an environment, specify the
[on_stop](by-subject/gitlab/ci/gitlab-ci-yaml.md) keyword across multiple
[deployment jobs](by-subject/gitlab/ci/gitlab-ci-jobs.md) for the same environment, as defined in the
.gitlab-ci.yml file.

When an environment is stopped, the matching on_stop actions from only successful deployment jobs are run in parallel, in no particular order.

> [!note]
> All on_stop actions for an environment must belong to the same pipeline. To use multiple on_stop actions in
> [downstream pipelines](https://docs.gitlab.com/pipelines/downstream_pipelines.md), you must configure the environment actions in
> the parent pipeline. For more information, see [downstream pipelines for deployments](https://docs.gitlab.com/pipelines/downstream_pipelines.md#advanced-example).

In the following example, for the test environment there are two deployment jobs:

- deploy-to-cloud-a
- deploy-to-cloud-b

When the environment is stopped, the system runs on_stop actions teardown-cloud-a and
teardown-cloud-b in parallel.

```yaml
deploy-to-cloud-a:
  script: echo "Deploy to cloud a"
  environment:
    name: test
    on_stop: teardown-cloud-a

deploy-to-cloud-b:
  script: echo "Deploy to cloud b"
  environment:
    name: test
    on_stop: teardown-cloud-b

teardown-cloud-a:
  script: echo "Delete the resources in cloud a"
  environment:
    name: test
    action: stop
  when: manual

teardown-cloud-b:
  script: echo "Delete the resources in cloud b"
  environment:
    name: test
    action: stop
  when: manual
```
