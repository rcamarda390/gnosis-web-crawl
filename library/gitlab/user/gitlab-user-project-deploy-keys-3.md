---
title: "Deploy keys: Related topics"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/deploy_keys
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Deploy keys: Related topics."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-deploy-keys.md
  - by-subject/gitlab/user/gitlab-user-project-deploy-keys-2.md
  - by-subject/gitlab/user/gitlab-user-project-deploy-keys-4.md
---

# Deploy keys

> Source: https://docs.gitlab.com/user/project/deploy_keys · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Deploy keys: Related topics.

## Related topics

- GitLab CLI [commands for deploy keys](https://gitlab.com/gitlab-org/cli/-/tree/main/docs/source/deploy-key)

## Deploy key is rejected

A deploy key is rejected when:

- The key owner is blocked.
- The key has expired.

When a deploy key is rejected, it cannot be used for any repository operations,
including pulls and pushes.

To resolve this issue:

- If the key owner is blocked, either unblock the user or change the key owner to an active user.
- If the key has expired, create a new deploy key.

## Deploy key cannot push to a protected branch

There are a few scenarios where a deploy key fails to push to a
[protected branch](https://docs.gitlab.com/user/repository/branches/protected.md).

- The owner associated with a deploy key does not have [membership](by-subject/gitlab/user/gitlab-user-project-members.md) to the project of the protected branch.
- The owner associated with a deploy key has [project membership permissions](https://docs.gitlab.com/permissions.md#project-permissions) lower than required to View project code.
- The deploy key does not have read-write permissions for the project.
- The deploy key has been revoked.
- No one is selected in [the Allowed to push and merge section](https://docs.gitlab.com/user/repository/branches/protected.md#protect-a-branch) of the protected branch.

This issue occurs because all deploy keys are associated with an account. Because the permissions for an account can change, this might lead to scenarios where a deploy key that was working is suddenly unable to push to a protected branch.

To resolve this issue, you can use the deploy keys API to create deploy keys for project service account users, instead of for your own users:

1. [Create a service account user](https://docs.gitlab.com/api/service_accounts.md#create-a-group-service-account).
1. [Create a personal access token](https://docs.gitlab.com/api/service_accounts.md#create-a-personal-access-token-for-a-group-service-account) for that service account user. This token must have at least the api scope.
1. [Invite the service account user to the project](https://docs.gitlab.com/profile/service_accounts.md#add-a-service-account-to-a-group-or-project).
1. Use the deploy key API to [create a deploy key for the service account user](https://docs.gitlab.com/api/deploy_keys.md#add-deploy-key):
