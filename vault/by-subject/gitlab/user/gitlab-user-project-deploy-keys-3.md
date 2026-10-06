---
title: "Deploy keys: Revoke project access of a deploy key"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/deploy_keys
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Deploy keys: Revoke project access of a deploy key."
relates_to: ["gitlab-user-project-deploy-keys", "gitlab-user-project-deploy-keys-2", "gitlab-user-project-deploy-keys-4"]
---

# Deploy keys

> Source: https://docs.gitlab.com/user/project/deploy_keys · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Deploy keys: Revoke project access of a deploy key.

## Revoke project access of a deploy key

To revoke a deploy key's access to a project, you can disable it. Any service that relies on
a deploy key stops working when the key is disabled.

Prerequisites:

- You must have the Maintainer or Owner role for the project.

To disable a deploy key:

1. In the top bar, select **Search or go to** and find your project.
1. In the left sidebar, select **Settings** > **Repository**.
1. Expand **Deploy keys**.
1. Select **Disable** ({{< icon name="cancel" >}}).

What happens to the deploy key when it is disabled depends on the following:

- If the key is publicly accessible, it is removed from the project but still available in the
  **Publicly accessible deploy keys** tab.
- If the key is privately accessible and only in use by this project, it is deleted.
- If the key is privately accessible and also in use by other projects, it is removed from the
  project, but still available in the **Privately accessible deploy keys** tab.

## Related topics

- GitLab CLI [commands for deploy keys](https://gitlab.com/gitlab-org/cli/-/tree/main/docs/source/deploy-key)

## Deploy key is rejected

A deploy key is rejected when:

- The key owner is blocked.
- The key has expired.

When a deploy key is rejected, it cannot be used for any repository operations,
including pulls and pushes.

To resolve this issue:

- If the key owner is blocked, either unblock the user or [change the key owner](#set-the-owner-of-a-deploy-key) to an active user.
- If the key has expired, create a new deploy key.

## Deploy key cannot push to a protected branch

There are a few scenarios where a deploy key fails to push to a
[protected branch](../repository/branches/protected.md).

- The owner associated with a deploy key does not have [membership](../members/_index.md) to the project of the protected branch.
- The owner associated with a deploy key has [project membership permissions](../../permissions.md#project-permissions) lower than required to **View project code**.
- The deploy key does not have [read-write permissions for the project](#edit-project-access-permissions-of-a-deploy-key).
- The deploy key has been [revoked](#revoke-project-access-of-a-deploy-key).
- **No one** is selected in [the **Allowed to push and merge** section](../repository/branches/protected.md#protect-a-branch) of the protected branch.

This issue occurs because all deploy keys are associated with an account. Because the permissions for an account can change, this might lead to scenarios where a deploy key that was working is suddenly unable to push to a protected branch.

To resolve this issue, you can use the deploy keys API to create deploy keys for project service account users, instead of for your own users:

1. [Create a service account user](../../../api/service_accounts.md#create-a-group-service-account).
1. [Create a personal access token](../../../api/service_accounts.md#create-a-personal-access-token-for-a-group-service-account) for that service account user. This token must have at least the `api` scope.
1. [Invite the service account user to the project](../../profile/service_accounts.md#add-a-service-account-to-a-group-or-project).
1. Use the deploy key API to [create a deploy key for the service account user](../../../api/deploy_keys.md#add-deploy-key):
