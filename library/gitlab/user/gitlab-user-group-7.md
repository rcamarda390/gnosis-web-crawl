---
title: "Groups: Add users to a group"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/group
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Groups: Add users to a group."
relates_to:
  - by-subject/gitlab/user/gitlab-user-group.md
  - by-subject/gitlab/user/gitlab-user-group-6.md
  - by-subject/gitlab/user/gitlab-user-group-8.md
---

# Groups

> Source: https://docs.gitlab.com/user/group · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Groups: Add users to a group.

## Add users to a group

- Access expiration date for direct members of subgroups and projects [removed](https://gitlab.com/gitlab-org/gitlab/-/issues/471051) in GitLab 17.4.

You can give a user access to all projects in a group.

Prerequisites:

- You must have the Owner role for the group.
- For GitLab Self-Managed instances:
  - If [new user account creation is disabled](https://docs.gitlab.com/administration/settings/sign_up_restrictions.md#disable-new-user-account-creation), an administrator must add the user.
  - If [user invitations are not allowed](https://docs.gitlab.com/administration/settings/visibility_and_access_controls.md#prevent-invitations-to-groups-and-projects), an administrator must add the user.
  - If [administrator approval is enabled](https://docs.gitlab.com/administration/settings/sign_up_restrictions.md#turn-on-administrator-approval-for-role-promotions), an administrator must approve the invitation.

1. In the top bar, select Search or go to and find your group.
1. In the left sidebar, select Manage > Members.
1. Select Invite members.
1. If the user:

   - Has a GitLab account, enter the user's username.
   - Doesn't have a GitLab account, enter the user's email address.

1. Select a [default role](https://docs.gitlab.com/permissions.md) or [custom role](https://docs.gitlab.com/custom_roles/_index.md).
1. Optional. For Access expiration date, enter or select a date.
   From that date onward, the user can no longer access the project.

   If you enter an access expiration date, the group member gets an email notification
   seven days before their access expires.

   > [!warning]
   > Maintainers have full permissions until their role expires, including the ability to
   > extend their own access expiration date.

1. Select Invite.
   If you invite the user by their:

## Add users to a group (cont. 1)

   - GitLab username, the user is added to the member list.
   - Email address, the user receives an email invitation and is prompted to create an account.
     If the invitation is not accepted, GitLab sends reminder emails two, five, and ten days later.
     Unaccepted invites are automatically deleted after 90 days.

Members that are not automatically added are displayed on the Invited tab.
This tab includes users who:

- Have not yet accepted the invitation.
- Are waiting for [approval from an administrator](https://docs.gitlab.com/administration/moderate_users.md).
- Exceed the group user cap.

## View users pending promotion

If [administrator approval for role promotions](https://docs.gitlab.com/administration/settings/sign_up_restrictions.md#turn-on-administrator-approval-for-role-promotions) is turned on, membership requests that promote existing users into a billable role require administrator approval.

To view users pending promotion:

1. In the top bar, select Search or go to and find your group.
1. In the left sidebar, select Manage > Members.
1. Select the Role promotions tab.

If the Role promotions tab is not displayed, the group has no pending promotions.

## Remove a member from the group

Prerequisites:

- You must have the Owner role.
- The member must have direct membership in the group. If
  membership is inherited from a parent group, then the member can be removed
  from the parent group only.

To remove a member from a group:

1. In the top bar, select Search or go to and find your group.
1. In the left sidebar, select Manage > Members.
1. Next to the member you want to remove, select the vertical ellipsis .
1. Select Remove member.
1. Optional. On the Remove member confirmation dialog, select one or both checkboxes:
   - Also remove direct user membership from subgroups and projects
   - Also unassign this user from linked issues and merge requests
1. Select Remove member.

GitLab administrators can also [ensure removed users cannot invite themselves back](by-subject/gitlab/user/gitlab-user-project-members.md).
