---
title: "Delete users: Associated records"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/profile/account/delete_account
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Delete users: Associated records."
relates_to: ["gitlab-user-profile-account-delete-account", "gitlab-user-profile-account-delete-account-3"]
---

# Delete users

> Source: https://docs.gitlab.com/user/profile/account/delete_account · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Delete users: Associated records.

## Associated records

When deleting users, you can either:

- Delete just the user, but move contributions to a ghost user:
  - This internal user acts as a container for all deleted users' contributions.
  - On GitLab.com, this user is called Ghost User (`@ghost1`).
  - The user's profile and personal projects are deleted, instead of moved to Ghost User.
- Delete the user and their contributions, including:
  - Abuse reports.
  - Emoji reactions.
  - Groups of which the user is the only user with the Owner role.
  - Personal access tokens.
  - Epics.
  - Issues.
  - Merge requests.
  - Snippets.
  - [Notes and comments](../../../api/notes.md)
    on other users' [commits](../../project/repository/_index.md#commit-changes-to-a-repository),
    [epics](../../group/epics/_index.md),
    [issues](../../project/issues/_index.md),
    [merge requests](../../project/merge_requests/_index.md)
    and [snippets](../../snippets.md).

In both cases, commits retain [user information](https://git-scm.com/book/en/v2/Git-Internals-Git-Objects#_git_commit_objects)
and therefore data integrity within a [Git repository](../../project/repository/_index.md).

An alternative to deleting is [blocking a user](../../../administration/moderate_users.md#block-a-user).

When a user is deleted from an [abuse report](../../../administration/review_abuse_reports.md) or spam log, these associated
records are always removed.

The deleting associated records option can be requested in the [API](../../../api/users.md#delete-a-user) as well as
the **Admin** area.

## Associated records (cont. 1)

> [!warning]
> User approvals are associated with a user ID. Other user contributions do not have an associated user ID. When you
> delete a user and their contributions are moved to a ghost user, the approval contributions refer to a missing or
> invalid user ID. Instead of deleting users, consider [blocking](../../../administration/moderate_users.md#block-a-user),
> [banning](../../../administration/moderate_users.md#ban-a-user), or [deactivating](../../../administration/moderate_users.md#deactivate-a-user)
> them.

## Delete the root account on a GitLab Self-Managed instance

{{< details >}}

- Offering: GitLab Self-Managed

{{< /details >}}

> [!warning]
> The root account is the most privileged account on the system. Deleting the root account might result in losing access to the instance [**Admin** area](../../../administration/admin_area.md) if there is no other administrator available on the instance.

You can delete the root account using either the UI or the [GitLab Rails console](../../../administration/operations/rails_console.md).

Before you delete the root account:

1. If you have created any [project](../../project/settings/project_access_tokens.md) or [personal access tokens](../personal_access_tokens.md) for the root account and use them in your workflow, transfer any necessary permissions or ownership from the root account to the new administrator.
1. [Back up your GitLab Self-Managed instance](../../../administration/backup_restore/backup_gitlab.md).
1. Consider [deactivating](../../../administration/moderate_users.md#deactivate-a-user) or [blocking](../../../administration/moderate_users.md#block-and-unblock-users) the root account instead.

## Use the UI

Prerequisites:

- You must be an administrator for the GitLab Self-Managed instance.

To delete the root account:

1. In the **Admin** area, [create a new user with administrator access](create_accounts.md#create-a-user-in-the-admin-area). This ensures that you maintain administrator access to the instance whilst mitigating the risks associated with deleting the root account.
1. [Delete the root account](#delete-users-and-user-contributions).
