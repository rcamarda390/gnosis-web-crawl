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
---

# Sharing projects and groups

> Source: https://docs.gitlab.com/user/project/members/sharing_projects_groups · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Sharing projects and groups: Member access and roles.

## Member access and roles

When you invite a group to a project, the following members get access to the project:

- Direct group members.
- Inherited group members.
- Members of other groups that are shared with the invited group.

Each member's access depends on:

- Their role in the group.
- The maximum role you choose when you invite the group.

Invited members keep the lower of these two roles. For example, if a member has the Guest
role in their group, and you add their group to a project with a maximum role of Maintainer,
they keep the Guest role in the project.

In addition:

- On the group's page, the project is listed on the Shared projects tab.
- On the project's Members page, the group is listed on the Groups tab. This list includes both public and private groups.
- On the project's Members page, the members of the invited group are listed on the Members tab.
- On the usage quota page, members who have the Project Invite badge next to their profile count towards the billable members of the shared project's top-level group.

The invited group's name and membership source are [masked](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/144638) on the Members and the Groups tabs,
unless one of the following applies:

- The invited group is public.
- The current user is a member of the invited group.
- The current user is an Owner of the project.

> [!note]
> The invited group's name and membership source are masked from members who do not have access to the invited group.
> Project Owners can see the membership details of invited groups to help them manage access to their projects.

## Examples

A project in the namespace group/subgroup01/project:

- Can be shared with group/subgroup02 or group/subgroup01/subgroup03.
- Can be shared with group_abc unless the project's top-level group does not allow the project to be shared outside the hierarchy.

For a project that was created by Group 1:

- The members of Group 1 have access to the project.
- The Owner of Group 1 can invite Group 2 to the project.
  This way, members of both Group 1 and Group 2 have access to the shared project.

## Invite a group to a project

- [Changed](https://gitlab.com/gitlab-org/gitlab/-/issues/219230) to display invited group members on the Members tab of the Members page in GitLab 16.10 [with a feature flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named webui_members_inherited_users. Disabled by default.
- Feature flag webui_members_inherited_users [enabled on GitLab.com and GitLab Self-Managed](https://gitlab.com/gitlab-org/gitlab/-/issues/219230) in GitLab 17.0.
- Access expiration date for direct members of subgroups and projects [removed](https://gitlab.com/gitlab-org/gitlab/-/issues/471051), and feature flag webui_members_inherited_users [removed](https://gitlab.com/gitlab-org/gitlab/-/issues/364078) in GitLab 17.4.

Prerequisites:

- You must have the Owner role for the project.
- Sharing the project with other groups must not be prevented.
- You must be a member of the invited group or subgroup.

To invite a group to a project:

1. In the top bar, select Search or go to and find your project.
1. In the left sidebar, select Manage > Members.
1. Select Invite a group.
1. In the Select a group to invite list, select the group you want to invite.
1. From the Select maximum role list, select the [role](https://docs.gitlab.com/user/permissions.md) the invited group's members can have in the project. Invited members receive the lower of:
   - The maximum role you select
   - Their existing role in the group

   Invited group members cannot have a higher role in the project than they have in the group. For more information, see member access and roles.
1. Optional. Select an Access expiration date.
   From that date onward, the invited group can no longer access the project.
1. Select Invite.

The invited group is displayed on the Groups tab.
You can also use the REST API to [list a project's invited groups](https://docs.gitlab.com/api/projects.md#list-all-invited-groups-in-a-project).

Private groups are:
