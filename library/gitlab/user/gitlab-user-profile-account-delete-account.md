---
title: "Delete users"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/profile/account/delete_account
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Delete users."
relates_to:
  - by-subject/gitlab/user/gitlab-user-profile-account-delete-account-2.md
---

# Delete users

> Source: https://docs.gitlab.com/user/profile/account/delete_account · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-11-25 · Task: Use Delete users.

- Tier: Free, Premium, Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

Users can be deleted from a GitLab instance, either by:

- The user themselves.
- An administrator.

> [!note]
> Deleting a user deletes all projects in that user namespace.

## Delete your own account

- Offering: GitLab.com, GitLab Self-Managed

- Delay between a user deleting their own account and deletion of the user record introduced in GitLab 16.0 [with a feature flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named delay_delete_own_user. Enabled by default on GitLab.com.

> [!note]
> On GitLab Self-Managed, this feature is disabled by default. Use the
> [application settings API](https://docs.gitlab.com/api/settings.md) to enable the
> delay_user_account_self_deletion setting for the instance.

You can schedule your account for deletion. When you delete your account, it enters a pending
deletion state. Generally, deletions complete in one or two hours but can take up to seven days for
accounts that are associated with comments, issues, merge requests, notes, or snippets.

While your account is pending deletion:

- Your account is [blocked](https://docs.gitlab.com/administration/moderate_users.md#block-a-user).
- You cannot create a new account with the same username.
- You cannot create a new account with the same primary email address unless you change the
  email address first.

> [!note]
> After the account is deleted, any user can create a user account with the same username. If
> another user takes the username, you cannot reclaim it.

To delete your own account:

1. In the upper-right corner, select your avatar.
1. Select Edit profile.
1. In the left sidebar, select Account.
1. Select Delete account.

If you cannot delete your account on GitLab.com, submit a [personal data request](https://support.gitlab.io/personal-data-request/)
to remove your account and data from GitLab.

## Delete users and user contributions

- Tier: Free, Premium, Ultimate
- Offering: GitLab Self-Managed, GitLab Dedicated

Prerequisites:

- You must be an administrator for the instance.

To delete a user:

1. In the upper-right corner, select Admin.
1. In the left sidebar, select Overview > Users.
1. Select a user.
1. Under the Account tab, select:
   - Delete user to delete only the user but maintain their associated records. You can't use this option if
     the selected user is the sole owner of any groups.
   - Delete user and contributions to delete the user and their associated records. This option also removes all groups (and
     projects within these groups) where the user is the sole direct Owner of a group. Inherited ownership doesn't apply.

> [!warning]
> Using the Delete user and contributions option may result in removing more data than intended. See
> associated records for additional details.
