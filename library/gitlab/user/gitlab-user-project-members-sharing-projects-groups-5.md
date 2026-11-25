---
title: "Sharing projects and groups: View shared groups"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/members/sharing_projects_groups
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Sharing projects and groups: View shared groups."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-members-sharing-projects-groups.md
  - by-subject/gitlab/user/gitlab-user-project-members-sharing-projects-groups-4.md
---

# Sharing projects and groups

> Source: https://docs.gitlab.com/user/project/members/sharing_projects_groups · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Sharing projects and groups: View shared groups.

## View shared groups

A shared group is a group that has invited your group members to access its resources through the Invite a group action.

To view groups that have shared access with your group:

1. In the top bar, select Search or go to and find your group.
1. On the group page, select the Shared groups tab.

A list of shared groups is displayed.
You can also use the REST API to [list a group's shared groups](https://docs.gitlab.com/api/groups.md#list-shared-groups).

## Prevent inviting groups outside the group hierarchy

You can configure a top-level group so its subgroups and projects
cannot invite other groups outside of the top-level group's hierarchy.
This option is only available for top-level groups.

For example, in the following group and project hierarchy:

- Animals > Dogs > Dog Project
- Animals > Cats
- Plants > Trees

If you prevent inviting groups outside the hierarchy for the Animals group:

- Dogs can invite the group Cats.
- Dogs cannot invite the group Trees.
- Dog Project can invite the group Cats.
- Dog Project cannot invite the group Trees.

To prevent inviting groups outside of the group's hierarchy:

1. In the top bar, select Search or go to and find your group.
1. In the left sidebar, select Settings > General.
1. Expand Permissions and group features.
1. Select Members cannot invite groups outside of <group_name> and its subgroups.
1. Select Save changes.

## Setting up a group for collaboration

If you intend to collaborate with external users on projects in your group, consider the following best practices:

- Structure your groups and subgroups logically based on organizational needs. Avoid creating unnecessary groups.
- If you have a lot of users to manage, consider organizing users in groups separate from the groups organizing projects. Share these user groups into the groups and projects they need access to.
- Carefully consider which groups you invite to your projects. Invite only groups that need access, to prevent oversharing and maintain security.
- When you invite a group:
  - Set the maximum role appropriately. It's better to assign the minimum permissions needed, instead of defaulting to the highest role.
  - Members from subgroups of the invited group do not gain access to the project. You might prefer to invite subgroups separately instead.
- Check the maximum role of users who belong to multiple groups with access to a project. To prevent unintended high permissions, you might want to change the users' roles.
- Periodically review group access to shared projects and update as appropriate. If a group no longer needs access to a project, remove it.
