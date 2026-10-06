---
title: "Environments: Stop an environment after a certain time period"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/environments
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Environments: Stop an environment after a certain time period."
relates_to: ["gitlab-ci-environments", "gitlab-ci-environments-5", "gitlab-ci-environments-7"]
---

# Environments

> Source: https://docs.gitlab.com/ci/environments · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Environments: Stop an environment after a certain time period.

## Stop an environment after a certain time period

You can set an environment to stop automatically after a certain time period.

> [!note]
> Due to resource limitations, a background worker for stopping environments runs only once every
> hour. This means that environments may not be stopped after the exact time period specified, but are
> instead stopped when the background worker detects expired environments.

In your `.gitlab-ci.yml` file, specify the [`environment:auto_stop_in`](../yaml/_index.md#environmentauto_stop_in)
keyword. Specify the time period in natural language, such as `1 hour and 30 minutes` or `1 day`.
After the time period passes, GitLab automatically starts a job to stop the environment.

In the following example:

- Each commit on a merge request runs a `review_app` job that deploys the latest change to the
  environment and resets its expiry period.
- If the environment is inactive for more than a week, GitLab automatically runs the
  `stop_review_app` job to stop the environment.

```yaml
review_app:
  script: deploy-review-app
  environment:
    name: review/$CI_COMMIT_REF_SLUG
    on_stop: stop_review_app
    auto_stop_in: 1 week
  rules:
    - if: $CI_MERGE_REQUEST_ID

stop_review_app:
  script: stop-review-app
  environment:
    name: review/$CI_COMMIT_REF_SLUG
    action: stop
  rules:
    - if: $CI_MERGE_REQUEST_ID
      when: manual
```

The [`environment:action`](../yaml/_index.md#environmentaction) keyword can be used to reset the time
that an environment is scheduled to stop. For more information, see
[Access an environment for preparation or verification purposes](#access-an-environment-for-preparation-or-verification-purposes).

#### View an environment's scheduled stop date and time

When an environment has been [scheduled to stop after a specified time period](#stop-an-environment-after-a-certain-time-period),
you can view its expiration date and time.

To view an environment's expiration date and time:

## Stop an environment after a certain time period (cont. 1)

1. In the top bar, select **Search or go to** and find your project.
1. In the left sidebar, select **Operate** > **Environments**.
1. Select the name of the environment.

The expiration date and time is displayed in the upper-left corner, next to the environment's name.

#### Override an environment's scheduled stop date and time

When an environment has been [scheduled to stop after a specified time period](#stop-an-environment-after-a-certain-time-period),
you can override its expiration.

To override an environment's expiration in the UI:

1. In the top bar, select **Search or go to** and find your project.
1. In the left sidebar, select **Operate** > **Environments**.
1. Select the environment name.
1. In the upper-right corner, select the thumbtack ({{< icon name="thumbtack" >}}).

To override an environment's expiration in the `.gitlab-ci.yml`:

1. Open the project's `.gitlab-ci.yml`.
1. Update the `auto_stop_in` setting of the corresponding deploy job to `auto_stop_in: never`.

The `auto_stop_in` setting is overridden and the environment remains active until it's stopped
manually.

## Clean up stale environments

Clean up stale environments when you want to stop old environments in a project.

Prerequisites:

- You must have the Maintainer or Owner role.

To clean up stale environments:

1. In the top bar, select **Search or go to** and find your project.
1. In the left sidebar, select **Operate** > **Environments**.
1. Select **Clean up environments**.
1. Select the date to use for determining which environments to consider stale.
1. Select **Clean up**.

Active environments that haven't been updated after the specified date are stopped.
Protected environments are ignored and not stopped.
