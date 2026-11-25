---
title: "Sharing projects and groups: Invite a group to a project (cont. 1)"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/members/sharing_projects_groups
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Sharing projects and groups: Invite a group to a project (cont. 1)."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-members-sharing-projects-groups.md
  - by-subject/gitlab/user/gitlab-user-project-members-sharing-projects-groups-2.md
  - by-subject/gitlab/user/gitlab-user-project-members-sharing-projects-groups-4.md
---

# Sharing projects and groups

> Source: https://docs.gitlab.com/user/project/members/sharing_projects_groups · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Sharing projects and groups: Invite a group to a project (cont. 1).

## Invite a group to a project (cont. 1)

- Masked from unauthorized users.
- Displayed in project settings for protected branches, protected tags, and protected environments.

The Members tab shows:

- Members who were directly added to the project.
- Inherited members of the group [namespace](by-subject/gitlab/user/gitlab-user-namespace.md) that the project was added to.

The members of the invited group are not displayed on the Members tab unless the webui_members_inherited_users feature flag is enabled.

#### Examples

A project with the name project-01 has the following direct members:

- User A, Owner
- User B, Maintainer

A group with the name group-01 has the following direct members:

- User C, Owner
- User D, Maintainer
- User E, Reporter

When group-01 is invited to project-01 with Developer permissions, users have the following roles:

- User A, Owner
- User B, Maintainer
- User C, Developer
- User D, Developer
- User E, Reporter

When group-01 is invited to project-01 with Owner permissions, users have the following roles:

- User A, Owner
- User B, Maintainer
- User C, Owner
- User D, Maintainer
- User E, Reporter

## View shared projects

A shared project is a project that has invited your group members to access its resources through the Invite a group action.

To view projects that have shared access with your group:

1. In the top bar, select Search or go to and find your group.
1. On the group page, select the Shared projects tab.

A list of shared projects is displayed.
You can also use the REST API to [list a group's shared projects](https://docs.gitlab.com/api/groups.md#list-shared-projects).

## Prevent a project from being shared with groups

Sharing a project with another group increases the number of users who can invite yet more members to the project.
Each (sub)group can be an additional source of access permissions,
which can be confusing and difficult to control.

To prevent a project from being shared with other groups:

1. In the top bar, select Search or go to and find your group.
1. In the left sidebar, select Settings > General.
1. Expand the Permissions and group features section.
1. Select Projects in <group_name> cannot be shared with other groups.
1. Select Save changes.

When this setting is enabled:

- It applies to all subgroups, unless overridden by a group Owner.
- Groups already added to a project lose access to it.

When this setting is disabled:

- It applies to this group only, not to its subgroups.
- To disable this setting for all subgroups, you must update each subgroup individually.

## Sharing groups

When you want another group's members to have access to your group,
you can invite the [group](by-subject/gitlab/user/gitlab-user-group.md) to your group.
The group's direct members get access to the group, which becomes a shared group.

Only direct members of the invited group get access to the shared group, not inherited, shared, or subgroup members. To grant subgroup members access, invite the subgroup directly.

The following table provides an overview of the group members that get access to a shared group:

| Group member source                                        | Access to shared group |
|------------------------------------------------------------|------------------------|
| Direct member of the group that is invited | Yes |
| Inherited member of the group that is invited | No |
| Shared member of the group that is invited | No |
| Member of a subgroup, but not of the group that is invited | No |
