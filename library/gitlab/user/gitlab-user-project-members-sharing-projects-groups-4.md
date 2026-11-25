---
title: "Sharing projects and groups: Member access and roles"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/members/sharing_projects_groups
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Sharing projects and groups: Member access and roles."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-members-sharing-projects-groups.md
  - by-subject/gitlab/user/gitlab-user-project-members-sharing-projects-groups-3.md
  - by-subject/gitlab/user/gitlab-user-project-members-sharing-projects-groups-5.md
---

# Sharing projects and groups

> Source: https://docs.gitlab.com/user/project/members/sharing_projects_groups · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Sharing projects and groups: Member access and roles.

## Member access and roles

Each member's access depends on:

- Their role in the invited group.
- The maximum role you choose when you invite the group.

Invited members keep the lower of these two roles. For example, if a member has the Guest
role in their group, and you invite their group to another group with a maximum role of Maintainer,
they keep the Guest role in the new group.

After you invite a group to your group:

- On the group's overview page, groups that this group has been shared with are listed on the Shared groups tab.
- On the group's Members page, the invited group is listed on the Groups tab. This list includes both public and private groups.
- On the group's Members page, the members of the invited group are listed on the Members tab.
- On the group's usage quota page, direct members of the invited group who have the Group Invite badge next to their profile count towards the billable members of the inviting group.

The invited group's name and membership source are [masked](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/144638) on the Members and the Groups tabs,
unless one of the following applies:

- The invited group is public.
- The current user is a member of the invited group.
- The current user is an Owner of the project.

> [!note]
> The invited group's name and membership source are masked from members who do not have access to the invited group.
> However, even if group Owners cannot access the private invited group, they can see the source of private invited group members.
> This behavior is intended to help group Owners to better manage the memberships of the groups they own.

## Examples

User A is a direct member of Group 1 and has the Maintainer role for the group.
Group 2 invites Group 1 with the Developer role.
User A has the Developer role in Group 2.

User B is an inherited member of Group 1. This user doesn't get access to Group 2 when Group 1 is invited.

## Invite a group to a group

- Access expiration date for direct members of subgroups and projects [removed](https://gitlab.com/gitlab-org/gitlab/-/issues/471051) in GitLab 17.4.

Similar to how you invite a group to a project, you can invite a group to another group.

Prerequisites:

- You must have the Owner role for the group you want to invite others to.
- You must be a member of the invited group or subgroup.

To invite a group to your group:

1. In the top bar, select Search or go to and find your group.
1. In the left sidebar, select Manage > Members.
1. Select Invite a group.
1. In the Select a group to invite list, select the group you want to invite.
1. From the Select maximum role list, select the [role](https://docs.gitlab.com/user/permissions.md) the invited group's members can have in the group. Invited members receive the lower of:
   - The maximum role you select
   - Their existing role in the invited group

   Invited members cannot have a higher role than they have in the invited group. For more information, see member access and roles.
1. Select the highest [role](https://docs.gitlab.com/user/permissions.md) or [custom role](https://docs.gitlab.com/user/custom_roles/_index.md#assign-a-custom-role-to-an-invited-group) for users in the group.
1. Optional. Select an Access expiration date.
   From that date onward, the invited group can no longer access the group.
1. Select Invite.

## Remove an invited group

To remove an invited group:

1. In the top bar, select Search or go to and find your group.
1. In the left sidebar, select Manage > Members.
1. Select the Groups tab.
1. To the right of the group you want to remove, select Remove group .

When you remove the invited group from your group:

- All direct members of the invited group no longer have access to your group.
- Members of the invited group no longer count towards the billable members of your group.
