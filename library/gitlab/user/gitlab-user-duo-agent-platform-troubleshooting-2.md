---
title: "Troubleshooting the GitLab Duo Agent Platform: Session is stuck in created state"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/duo_agent_platform/troubleshooting
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Troubleshooting the GitLab Duo Agent Platform: Session is stuck in created state."
relates_to:
  - by-subject/gitlab/user/gitlab-user-duo-agent-platform-troubleshooting.md
  - by-subject/gitlab/user/gitlab-user-duo-agent-platform-troubleshooting-3.md
---

# Troubleshooting the GitLab Duo Agent Platform

> Source: https://docs.gitlab.com/user/duo_agent_platform/troubleshooting · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Troubleshooting the GitLab Duo Agent Platform: Session is stuck in created state.

## Session is stuck in created state

If a session for your flow does not start:

- Ensure push rules are configured.

### Configure push rules to allow a service account

In the GitLab UI, foundational flows use a service account that:

- Creates commits with its own email address.
- Creates a [workload pipeline](https://docs.gitlab.com/ci/pipelines/pipeline_types.md#workload-pipeline).

Prerequisites:

- Administrator access.

To configure push rules for a project:

1. Find the email address associated with the service account:
   1. In the upper-right corner, select Admin.
   1. Select Overview > Users and search for the account associated with the flow.
      The account follows the pattern duo-[flow-name]-[top-level-group-name].
   1. Locate the service account user and copy the email address.

1. Allow the email address to push to the project:
   1. In the top bar, select Search or go to and find your project.
   1. Select Settings > Repository.
   1. Expand Push rules.
   1. In Commit author's email, add a regular expression that allows the email address you just copied.
   1. Select Save push rules.

1. Allow the duo/ and duo-developer-backup/ branch prefixes:
   1. In the Push rules section, find Branch name.
   1. Add a regular expression that allows branches starting with duo/fix/, duo/feature/,
      duo/update/, duo/refactor/, or duo/docs/.
      The Developer Flow also pushes a duo-developer-backup/ branch before it force-pushes,
      so allow that prefix too.
      For example: ^(duo/(fix|feature|update|refactor|docs)/.*|duo-developer-backup/.*)
   1. Select Save push rules.

To create push rules for the instance:

1. In the upper-right corner, select Admin.
1. In the left sidebar, select Push rules.
1. Follow the previous steps to allow Commit author's email and Branch name.
1. Select Save push rules.

## A flow's job or session fails to start

If a job for a flow never starts, or the job is stuck at Starting job, no runner is available to
pick up the job. While the job waits for a runner, the session page (AI > Sessions) shows
Starting job and no alert. The session fails when the job fails. GitLab fails the job when it
drops a job that no runner picks up (stuck_or_timeout_failure), or when a project or subgroup
runner with the gitlab--duo tag takes the job (Duo Workflow cannot run on this runner).
In both cases, the Session failed to start alert appears.

If the job fails right away with no job log, check the runner scope requirement in the following list.

Flows run on runners that meet the following requirements:

- The runner has the gitlab--duo tag.
- The runner uses an executor that supports Docker images, like docker,
  docker-autoscaler, or kubernetes. The shell executor is not supported.
- The runner is an instance runner or a group runner assigned to the top-level group.

The duo_runner_restrictions feature flag is on by default.
With the flag on, a project or subgroup runner that has the gitlab--duo tag
can take the flow job.
GitLab then fails the job with the status Duo Workflow cannot run on this runner,
shows Duo Agent Platform cannot run on this runner on the job page, and writes no job log.
GitLab does not offer the job to another runner.

To resolve this issue:
