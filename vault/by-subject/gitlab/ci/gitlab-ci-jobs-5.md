---
title: "CI/CD Jobs: Cancel jobs"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/jobs
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use CI/CD Jobs: Cancel jobs."
relates_to: ["gitlab-ci-jobs", "gitlab-ci-jobs-4", "gitlab-ci-jobs-6"]
---

# CI/CD Jobs

> Source: https://docs.gitlab.com/ci/jobs · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use CI/CD Jobs: Cancel jobs.

## Cancel jobs

You can cancel a CI/CD job that hasn't completed yet.
When you cancel a job, what happens next depends on its state:

- For jobs that haven't started executing yet, the job is canceled immediately.
- For running jobs:
  1. The job is marked as `canceling`.
  1. The running command is allowed to complete. The rest of the commands in the job's
     [`before_script`](../yaml/_index.md#before_script) or [`script`](../yaml/_index.md#script) are skipped.
  1. If the job has an `after_script` section, it always starts and runs to completion.
  1. The job is marked as `canceled`.

If you need to cancel a job immediately without waiting for the `after_script`, use [force cancel](#force-cancel-a-job).

## Cancel a job

Prerequisites:

- You must have the Developer, Maintainer, or Owner role for the project,
  or the [minimum role required to cancel a pipeline or job](../pipelines/settings.md#restrict-roles-that-can-cancel-pipelines-or-jobs).

To cancel a job from a merge request:

1. In the top bar, select **Search or go to** and find your project.
1. From your merge request, do one of the following:
   - In the pipeline widget, next to the job you want to cancel, select **Cancel** ({{< icon name="cancel" >}}).
   - Select the **Pipelines** tab, next to the job you want to cancel, select **Cancel** ({{< icon name="cancel" >}}).

To cancel a job from the job log:

1. Go to the job's log page.
1. In the upper-right corner, select **Cancel** ({{< icon name="cancel" >}}).

To cancel a job from a pipeline:

1. In the top bar, select **Search or go to** and find your project.
1. In the left sidebar, select **Build** > **Pipelines**.
1. Find the pipeline that contains the job you want to cancel.
1. From the pipeline graph, next to the job you want to cancel, select **Cancel** ({{< icon name="cancel" >}}).

## Cancel all running jobs in a pipeline

You can cancel all jobs in a running pipeline at once.

1. In the top bar, select **Search or go to** and find your project.
1. Do one of the following:
   - Select **Build** > **Pipelines**.
   - Go to a merge request and select the **Pipelines** tab.
1. For the pipeline you want to cancel, select **Cancel the running pipeline** ({{< icon name="cancel" >}}).

## Force cancel a job

{{< history >}}

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/467107) as an [experiment](../../policy/development_stages_support.md) in GitLab 17.10 [with a feature flag](../../administration/feature_flags/_index.md) named `force_cancel_build`. Disabled by default.
- [Generally available](https://gitlab.com/gitlab-org/gitlab/-/issues/519313) in GitLab 17.11. Feature flag `force_cancel_build` removed.

{{< /history >}}

If you don't want to wait for `after_script` to finish or a job is unresponsive, you can force cancel it.
Force cancel immediately moves a job from the `canceling` state to `canceled`.

When you force cancel a job, the [job token](ci_job_token.md) is immediately revoked.
If the runner is still executing the job, it loses access to GitLab.
The runner aborts the job without waiting for `after_script` to complete.

Prerequisites:

- You must have the Maintainer or Owner role for the project.
- The job must be in the `canceling` state, which requires:
  - GitLab 17.0 and later.
  - GitLab Runner 16.10 and later.

To force cancel a job:

1. Go to the job's log page.
1. In the upper-right corner, select **Force cancel**.
