---
title: "Troubleshooting the GitLab Duo Agent Platform: A flow's job or session fails to start"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/duo_agent_platform/troubleshooting
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Troubleshooting the GitLab Duo Agent Platform: A flow's job or session fails to start."
relates_to: ["gitlab-user-duo-agent-platform-troubleshooting", "gitlab-user-duo-agent-platform-troubleshooting-3"]
---

# Troubleshooting the GitLab Duo Agent Platform

> Source: https://docs.gitlab.com/user/duo_agent_platform/troubleshooting · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Troubleshooting the GitLab Duo Agent Platform: A flow's job or session fails to start.

## A flow's job or session fails to start

If a job for a flow never starts, or the job is stuck at `Starting job`, no runner is available to
pick up the job. On the session page (**AI** > **Sessions**), the `Session failed to start` alert
appears.

Flows run on runners that meet the following requirements:

- The runner has the `gitlab--duo` tag.
- The runner uses an executor that supports Docker images, like `docker`,
  `docker-autoscaler`, or `kubernetes`. The `shell` executor is not supported.
- The runner is an instance runner or a group runner assigned to the top-level group.
  Runners scoped to a subgroup or project do not pick up flow jobs unless the
  `duo_runner_restrictions` feature flag is turned off.

To resolve this issue:

1. On GitLab.com, confirm that [hosted runners](../../ci/runners/hosted_runners/_index.md)
   are turned on for the project. Hosted runners meet all of the requirements by default.
1. If you use your own runners, confirm that at least one runner meets the requirements:
   1. In the top bar, select **Search or go to** and find your project or top-level group.
   1. In the left sidebar, select **Build** > **Runners**.
   1. Confirm that a runner with the `gitlab--duo` tag is online.
1. Optional. [Verify the runner configuration](flows/execution/_index.md#verify-the-runner-configuration)
   from project settings, which checks the tag, executor, and scope together.
1. If no runner meets the requirements, [configure a runner to execute flows](flows/execution/_index.md#configure-runners-to-execute-flows).

If a runner meets all of the requirements but jobs still do not start, check the following:

## A flow's job or session fails to start (cont. 1)

- The namespace has used all of its [compute minutes](../../ci/pipelines/instance_runner_compute_minutes.md#enforcement),
  which also removes access to hosted runners. A used-up quota can therefore look like a runner
  availability problem.
- The top-level group [restricts access by IP address](../group/access_and_permissions.md#restrict-group-access-by-ip-address).
  Hosted runners use dynamic IP addresses that cannot be added to an allowlist, so they cannot run
  flows for that group. Instead, configure your own runner at the top-level group.

## Error: `Something went wrong while requesting a review from GitLab Duo`

In GitLab 18.8 and earlier, this error message appears for Code Review Flow failures.
The following are the common root causes:

- The foundational flow service account was not created.
- The group membership lock is preventing the service account from being added to projects.
- You belong to multiple GitLab Duo namespaces and no default namespace is set.

In GitLab 18.9 and later, more specific error messages appear instead.
For more information, see [troubleshooting Code Review Flow](flows/foundational_flows/code_review/troubleshooting.md).

## Foundational flow service account not created

If a foundational flow is turned on but not working, the service account for the
top-level group might not have been created successfully.

To check whether the service account exists:

1. In the top bar, select **Search or go to** and find your top-level group.
1. In the left sidebar, select **Settings** > **Service Accounts**.
1. Look for an account named `duo-[flow-name]-[top-level-group-name]`.

If the account is missing, `CascadeSyncFoundationalFlowsWorker` might have failed to create it.
To verify the account is missing, check the Sidekiq logs for the following error:

```json
{
  "severity": "ERROR",
  "meta.caller_id": "Ai::Catalog::Flows::CascadeSyncFoundationalFlowsWorker",
  "message": "Cannot obtain an exclusive lease. There must be another instance already in execution.",
  "lease_key": "sidekiq:concurrency_limit:{ai/catalog/flows/cascade_sync_foundational_flows_worker}",
  "lease_timeout": 600
}
```

To resolve this issue, [turn off foundational flows](flows/foundational_flows/_index.md#turn-foundational-flows-on-or-off) and turn them back on after 10 minutes.
