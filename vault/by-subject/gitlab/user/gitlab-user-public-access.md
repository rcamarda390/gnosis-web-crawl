---
title: "Project and group visibility"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/public_access
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Project and group visibility."
relates_to: ["gitlab-user-public-access-2"]
---

# Project and group visibility

> Source: https://docs.gitlab.com/user/public_access · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Project and group visibility.

{{< details >}}

- Tier: Free, Premium, Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

{{< /details >}}

Projects and groups in GitLab can be private, internal, or public.

The visibility level of the project or group does not affect whether members of the project or group can see each other.
Projects and groups are intended for collaborative work. This work is only possible if all members know about each other.

Project or group members can see all members of the project or group they belong to.
Project or group members can see the origin of membership (the original project or group) of all members for the projects and groups they have access to.

## Private projects and groups

For private projects, only members of the private project or group can:

- Clone the project.
- View the public access directory (`/public`).

Users with the Guest role cannot clone the project.

Private groups can have only private subgroups and projects.

> [!note]
> When you [share a private group with another group](project/members/sharing_projects_groups.md#invite-a-group-to-a-group),
> users who don't have access to the private group can view a list of users who have access to the inviting group
> through the endpoint `https://gitlab.com/groups/<inviting-group-name>/-/autocomplete_sources/members`.
> However, the name and path of the private group are masked, and the users' membership source is not displayed.

## Internal projects and groups

{{< details >}}

- Tier: Free, Premium, Ultimate
- Offering: GitLab Self-Managed, GitLab Dedicated

{{< /details >}}

For internal projects, any authenticated user, including users with the Guest role, can:

- Clone the project.
- View the public access directory (`/public`).

Only internal members can view internal content.

[External users](../administration/external_users.md) cannot clone the project.

Internal groups can have internal or private subgroups and projects.

## Public projects and groups

For public projects, any user, including unauthenticated users, can:

- Clone the project.
- View the public access directory (`/public`).

Public groups can have public, internal, or private subgroups and projects.

> [!note]
> If an administrator restricts the
> [**Public** visibility level](../administration/settings/visibility_and_access_controls.md#restrict-visibility-levels),
> then the public access directory (`/public`) is visible only to authenticated users.

## Change project visibility

You can change the visibility of a project.

Prerequisites:

- You must have the Owner role for a project.

1. In the top bar, select **Search or go to** and find your project.
1. In the left sidebar, select **Settings** > **General**.
1. Expand **Visibility, project features, permissions**.
1. From the **Project visibility** dropdown list, select an option.
   The visibility setting for a project must be at least as restrictive
   as the visibility of its parent group. If the project is a fork, the visibility must
   be at least as restrictive as the visibility of its upstream project.
   For more information, see [fork visibility](project/repository/forking_workflow.md#create-a-fork).
1. Select **Save changes**.

## Change the visibility of individual features in a project

You can change the visibility of individual features in a project.

Prerequisites:

- You must have the Maintainer or Owner role for the project.

1. In the top bar, select **Search or go to** and find your project.
1. In the left sidebar, select **Settings** > **General**.
1. Expand **Visibility, project features, permissions**.
1. To enable or disable a feature, turn on or turn off the feature toggle.
1. Select **Save changes**.
