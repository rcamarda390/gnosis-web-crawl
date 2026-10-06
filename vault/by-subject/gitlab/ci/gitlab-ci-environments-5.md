---
title: "Environments: Stop an environment by using the UI"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/environments
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Environments: Stop an environment by using the UI."
relates_to: ["gitlab-ci-environments", "gitlab-ci-environments-4", "gitlab-ci-environments-6"]
---

# Environments

> Source: https://docs.gitlab.com/ci/environments · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Environments: Stop an environment by using the UI.

## Stop an environment by using the UI

> [!note]
> To trigger an `on_stop` action and manually stop an environment from the
> Environments view, the stop and deploy jobs must be in the same
> [`resource_group`](../yaml/_index.md#resource_group).

To stop an environment in the GitLab UI:

1. In the top bar, select **Search or go to** and find your project.
1. In the left sidebar, select **Operate** > **Environments**.
1. Next to the environment you want to stop, select **Stop**.
1. On the confirmation dialog, select **Stop environment**.

You can also [stop an environment without running the `on_stop` action](#stop-an-environment-without-running-the-on_stop-action).

## Default stopping behavior

GitLab automatically stops environments when the associated branch is deleted or merged.
This behavior persists even if no explicit `on_stop` CI/CD job is defined.

However, [issue 428625](https://gitlab.com/gitlab-org/gitlab/-/issues/428625) proposes to change this behavior
so that production and staging environments stop only if an explicit `on_stop` CI/CD job is defined.

You can configure an environment's stopping behavior with the
[`auto_stop_setting`](../../api/environments.md#update-an-existing-environment)
parameter in the Environments API.

## Stop an environment when a branch is deleted

You can configure environments to stop when a branch is deleted.

In the following example, a `deploy_review` job calls a `stop_review` job to clean up and stop the
environment.

- Both jobs must have the same [`rules`](../yaml/_index.md#rules)
  or [`only/except`](../yaml/deprecated_keywords.md#only--except) configuration. Otherwise,
  the `stop_review` job might not be included in all pipelines that include the
  `deploy_review` job, and you cannot trigger `action: stop` to stop the environment automatically.
- The job with [`action: stop` might not run](#the-job-with-action-stop-doesnt-run)
  if it's in a later stage than the job that started the environment.
- If you can't use [merge request pipelines](../pipelines/merge_request_pipelines.md),
  set [`GIT_STRATEGY`](../runners/configure_runners.md#git-strategy) to `none` or `empty`
  in the `stop_review` job. Then, the [runner](https://docs.gitlab.com/runner/) doesn't
  try to check out the code after the branch is deleted.

```yaml
deploy_review:
  stage: deploy
  script:
    - echo "Deploy a review app"
  environment:
    name: review/$CI_COMMIT_REF_SLUG
    url: https://$CI_ENVIRONMENT_SLUG.example.com
    on_stop: stop_review

stop_review:
  stage: deploy
  script:
    - echo "Remove review app"
  environment:
    name: review/$CI_COMMIT_REF_SLUG
    action: stop
  when: manual
```

## Stop an environment when a merge request is merged or closed

When you use the [merge request pipelines](../pipelines/merge_request_pipelines.md) configuration,
the `stop` trigger is automatically enabled.

In the following example, the `deploy_review` job calls a `stop_review` job to clean up and stop
the environment.

- When the [**Pipelines must succeed**](../../user/project/merge_requests/auto_merge.md#require-a-successful-pipeline-for-merge) setting is turned on,
  you can configure the [`allow_failure: true`](../yaml/_index.md#allow_failure)
  keyword on the `stop_review` job to prevent it from blocking your pipelines and merge requests.

```yaml
deploy_review:
  stage: deploy
  script:
    - echo "Deploy a review app"
  environment:
    name: review/$CI_COMMIT_REF_SLUG
    on_stop: stop_review
  rules:
    - if: $CI_MERGE_REQUEST_ID

stop_review:
  stage: deploy
  script:
    - echo "Remove review app"
  environment:
    name: review/$CI_COMMIT_REF_SLUG
    action: stop
  rules:
    - if: $CI_MERGE_REQUEST_ID
      when: manual
```

> [!note]
> When using this functionality together with merge trains, the `stop` job runs only if [duplicate pipelines are avoided](../jobs/job_rules.md#avoid-duplicate-pipelines).
