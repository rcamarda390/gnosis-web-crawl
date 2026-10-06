---
title: "Sharing projects and groups"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/members/sharing_projects_groups
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Sharing projects and groups."
relates_to: ["gitlab-user-project-members-sharing-projects-groups-2"]
---

# Sharing projects and groups

> Source: https://docs.gitlab.com/user/project/members/sharing_projects_groups · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Sharing projects and groups.

{{< details >}}

- Tier: Free, Premium, Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

{{< /details >}}

{{< history >}}

- [Changed](https://gitlab.com/gitlab-org/gitlab/-/issues/219230) to display invited group members on the Members tab of the Members page in GitLab 16.10 [with a feature flag](../../../administration/feature_flags/_index.md) named `webui_members_inherited_users`. Disabled by default.
- Feature flag `webui_members_inherited_users` was [enabled on GitLab.com and GitLab Self-Managed](https://gitlab.com/gitlab-org/gitlab/-/issues/219230) in GitLab 17.0.
- Feature flag `webui_members_inherited_users` [removed](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/163627) in GitLab 17.4. Members of invited groups displayed by default.
- In GitLab 18.0 group invites are limited to owners.

{{< /history >}}

You can share by invitation:

- A project with a group.
- A group with another group.

## Sharing projects

When you want a group to have access to your project,
you can invite the [group](../../group/_index.md) to the project.
The group's direct and inherited members get access to the project, which becomes a **shared project**.

In this case, inherited members are members that are inherited from parent groups into the groups that are invited.
Only members of the group that is invited get access to the shared project.
If you want to give members of a subgroup of the group you are inviting access to the project, you have to invite the subgroup.

The following table provides an overview of the group members that get access to a shared project.

| Group member source                                                  | Access to shared project |
|----------------------------------------------------------------------|--------------------------|
| Direct member of the group that is invited                           | {{< yes >}}              |
| Inherited member of the group that is invited                        | {{< yes >}}              |
| Shared member of the group that is invited[^supports-extending-project]              | {{< yes >}}              |
| Direct member of a subgroup, but not of the group that is invited    | {{< no >}}               |
| Inherited member of a subgroup, but not of the group that is invited | {{< no >}}               |

[^supports-extending-project]: GitLab supports extending project access to shared group members, but this approach is not recommended. [Epic 122](https://gitlab.com/groups/gitlab-org/-/epics/122) proposes changing this behavior and transitioning to a teams model for sharing groups.

The [visibility level](../../public_access.md) of the group you're inviting can't be more restrictive than the project.
For example, you can invite:

## Sharing projects (cont. 1)

- A **private** group to a **private** project.
- A **private** group to an **internal** project.
- A **private** group to a **public** project.
- An **internal** group to an **internal** project.
- An **internal** group to a **public** project.
- A **public** group to a **public** project.

If the project's top-level group does not allow the project to be shared outside the hierarchy,
the invited group or subgroup must be in the project's [namespace](../../namespace/_index.md).
