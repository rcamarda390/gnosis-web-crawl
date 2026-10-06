---
title: "Sharing projects and groups: Prevent a project from being shared with groups"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/members/sharing_projects_groups
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Sharing projects and groups: Prevent a project from being shared with groups."
relates_to: ["gitlab-user-project-members-sharing-projects-groups", "gitlab-user-project-members-sharing-projects-groups-3", "gitlab-user-project-members-sharing-projects-groups-5"]
---

# Sharing projects and groups

> Source: https://docs.gitlab.com/user/project/members/sharing_projects_groups · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Sharing projects and groups: Prevent a project from being shared with groups.

## Prevent a project from being shared with groups

Sharing a project with another group increases the number of users who can invite yet more members to the project.
Each (sub)group can be an additional source of access permissions,
which can be confusing and difficult to control.

To prevent a project from being shared with other groups:

1. In the top bar, select **Search or go to** and find your group.
1. In the left sidebar, select **Settings** > **General**.
1. Expand the **Permissions and group features** section.
1. Select **Projects in `<group_name>` cannot be shared with other groups**.
1. Select **Save changes**.

When this setting is enabled:

- It applies to all subgroups, unless overridden by a group Owner.
- Groups already added to a project lose access to it.

When this setting is disabled:

- It applies to this group only, not to its subgroups.
- To disable this setting for all subgroups, you must update each subgroup individually.

## Sharing groups

When you want another group's members to have access to your group,
you can invite the [group](../../group/_index.md) to your group.
The group's direct members get access to the group, which becomes a **shared group**.

Only direct members of the invited group get access to the shared group, not inherited, shared, or subgroup members. To grant subgroup members access, invite the subgroup directly.

The following table provides an overview of the group members that get access to a shared group:

| Group member source                                        | Access to shared group |
|------------------------------------------------------------|------------------------|
| Direct member of the group that is invited                 | {{< yes >}}            |
| Inherited member of the group that is invited              | {{< no >}}             |
| Shared member of the group that is invited                 | {{< no >}}             |
| Member of a subgroup, but not of the group that is invited | {{< no >}}             |

## Member access and roles

Each member's access depends on:

- Their role in the invited group.
- The maximum role you choose when you invite the group.

Invited members keep the lower of these two roles. For example, if a member has the Guest
role in their group, and you invite their group to another group with a maximum role of Maintainer,
they keep the Guest role in the new group.

After you invite a group to your group:

- On the group's overview page, groups that this group has been shared with are listed on the **Shared groups** tab.
- On the group's **Members** page, the invited group is listed on the **Groups** tab. This list includes both public and private groups.
- On the group's **Members** page, the members of the invited group are listed on the **Members** tab.
- On the group's usage quota page, direct members of the invited group who have the **Group Invite** badge next to their profile count towards the billable members of the inviting group.

The invited group's name and membership source are [masked](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/144638) on the **Members** and the **Groups** tabs,
unless one of the following applies:

- The invited group is public.
- The current user is a member of the invited group.
- The current user is an Owner of the project.

> [!note]
> The invited group's name and membership source are masked from members who do not have access to the invited group.
> However, even if group Owners cannot access the private invited group, they can see the source of private invited group members.
> This behavior is intended to help group Owners to better manage the memberships of the groups they own.

## Examples

`User A` is a direct member of `Group 1` and has the Maintainer role for the group.
`Group 2` invites `Group 1` with the Developer role.
`User A` has the Developer role in `Group 2`.

`User B` is an inherited member of `Group 1`. This user doesn't get access to `Group 2` when `Group 1` is invited.
