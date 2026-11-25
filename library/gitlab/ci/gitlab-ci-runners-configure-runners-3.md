---
title: "Configuring runners: Authentication token security"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/runners/configure_runners
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Configuring runners: Authentication token security."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-runners-configure-runners.md
  - by-subject/gitlab/ci/gitlab-ci-runners-configure-runners-2.md
  - by-subject/gitlab/ci/gitlab-ci-runners-configure-runners-4.md
---

# Configuring runners

> Source: https://docs.gitlab.com/ci/runners/configure_runners · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Configuring runners: Authentication token security.

## Authentication token security

Each runner uses a [runner authentication token](https://docs.gitlab.com/api/runners.md#registration-and-authentication-tokens)
to connect to and authenticate with a GitLab instance.

To help prevent the token from being compromised, you can have the
token rotate automatically at specified intervals. When the tokens are rotated,
they are updated for each runner, regardless of the runner's status (online or offline).

No manual intervention should be required, and no running jobs should be affected.
For more information about token rotation, see
[Runner authentication token does not update when rotated](https://docs.gitlab.com/ci/runners/new_creation_workflow.md#runner-authentication-token-does-not-update-when-rotated).

If you need to manually update the runner authentication token, you can run a
command to [reset the token](https://docs.gitlab.com/runner/commands/#gitlab-runner-reset-token).

## Reset the runner configuration authentication token

If a runner's authentication token is exposed, an attacker could use it to [clone the runner](https://docs.gitlab.com/runner/security/#cloning-a-runner).

To reset the runner configuration authentication token:

1. Delete the runner:
   - [Delete an instance runner](by-subject/gitlab/ci/gitlab-ci-runners-runners-scope.md).
   - [Delete a group runner](by-subject/gitlab/ci/gitlab-ci-runners-runners-scope.md).
   - [Delete a project runner](by-subject/gitlab/ci/gitlab-ci-runners-runners-scope.md).
1. Create a new runner so that it is assigned a new runner authentication token:
   - [Create an instance runner](by-subject/gitlab/ci/gitlab-ci-runners-runners-scope.md).
   - [Create a group runner](by-subject/gitlab/ci/gitlab-ci-runners-runners-scope.md).
   - [Create a project runner](by-subject/gitlab/ci/gitlab-ci-runners-runners-scope.md).
1. Optional. To verify that the previous runner authentication token has been revoked, use the [Runners API](https://docs.gitlab.com/api/runners.md#verify-authentication-for-a-registered-runner).

To reset runner configuration authentication tokens, you can also use the [Runners API](https://docs.gitlab.com/api/runners.md).

## Automatically rotate runner authentication tokens

You can specify an interval to rotate runner authentication tokens.
Regularly rotating runner authentication tokens helps minimize the risk of unauthorized access to your GitLab instance through compromised tokens.

Prerequisites:

- You must be an administrator.

To automatically rotate runner authentication tokens:

1. In the upper-right corner, select.
1. In the left sidebar, select >.
1. Expand.
1. Set the,, or time. Leave a field empty for no expiration.
1. Select.

Before the interval expires, runners automatically request a new runner authentication token.
For more information about token rotation, see
[Runner authentication token does not update when rotated](https://docs.gitlab.com/ci/runners/new_creation_workflow.md#runner-authentication-token-does-not-update-when-rotated).
