---
title: "Members of a project: Security considerations"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/members
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Members of a project: Security considerations."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-members.md
  - by-subject/gitlab/user/gitlab-user-project-members-3.md
---

# Members of a project

> Source: https://docs.gitlab.com/user/project/members · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-11-25 · Task: Use Members of a project: Security considerations.

## Security considerations

Git is a distributed version control system (DVCS).
Everyone who works with the source code has a local copy of the complete repository.

In GitLab, every project member with the Reporter, Developer, Maintainer, or Owner role can clone the repository to create
a local copy.
Users can upload the full repository anywhere after they obtain a local copy, including:

- Another project under their control.
- A different server.
- External hosting services.

Access controls cannot prevent the intentional sharing of source code by users who already have
access to the repository.
All Git management platforms have this inherent characteristic of distributed version control
systems.

While you cannot prevent intentional sharing by authorized users, you can take the following steps
to prevent unintentional sharing and information destruction:

- Control who can add users to a project.
- Use [protected branches](https://docs.gitlab.com/user/repository/branches/protected.md) to prevent unauthorized force pushes.
- Regularly review project membership and remove users who no longer require access.

## Add users to a project

- Access expiration date for direct members of subgroups and projects [removed](https://gitlab.com/gitlab-org/gitlab/-/issues/471051) in GitLab 17.4.

Add users to a project so they become direct members and have permission
to perform actions.

Prerequisites:

- You must have the Maintainer or Owner role.
- [Group membership lock](https://docs.gitlab.com/group/access_and_permissions.md#prevent-members-from-being-added-to-projects-in-a-group) must be disabled.
- For GitLab Self-Managed instances:
  - If [new user accounts are disabled](https://docs.gitlab.com/administration/settings/sign_up_restrictions.md#disable-new-user-account-creation), an administrator must add the user.
  - If [user invitations are not allowed](https://docs.gitlab.com/administration/settings/visibility_and_access_controls.md#prevent-invitations-to-groups-and-projects), an administrator must add the user.
  - If [administrator approval is enabled](https://docs.gitlab.com/administration/settings/sign_up_restrictions.md#turn-on-administrator-approval-for-role-promotions), an administrator must approve the invitation.

To add a user to a project:

1. In the top bar, select Search or go to and find your project.
1. In the left sidebar, select Manage > Members.
1. Select Invite members.
1. If the user:

   - Has a GitLab account, enter their username.
   - Doesn't have a GitLab account, enter their email address.

1. Select a [default role](https://docs.gitlab.com/permissions.md) or [custom role](https://docs.gitlab.com/custom_roles/_index.md).
1. Optional. Select an Access expiration date.
   From that date onward, the user can no longer access the project.

   If you selected an access expiration date, the project member gets an email notification
   seven days before their access expires.

   > [!warning]
   > Maintainers have full permissions until their role expires, including the ability to
   > extend their own access expiration date.

1. Select Invite.
   If you invited the user using their:

## Add users to a project (cont. 1)

   - GitLab username, they are added to the members list.
   - Email address, an invitation is sent to their email address, and they are prompted to create an account.
     If the invitation is not accepted, GitLab sends reminder emails two, five, and ten days later.
     Unaccepted invites are automatically deleted after 90 days.

## Which roles you can assign

The maximum role you can assign depends on whether you have the Maintainer or Owner
role for the group. For example, the maximum role you can set is:

- Owner (50), if you have the Owner role for the project.
- Maintainer (40), if you have the Maintainer role on the project.

The Owner [role](https://docs.gitlab.com/permissions.md#project-permissions) can be added for the group only.
