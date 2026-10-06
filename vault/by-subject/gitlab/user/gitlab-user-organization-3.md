---
title: "Organizations: Add a user to an organization"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/organization
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Organizations: Add a user to an organization."
relates_to: ["gitlab-user-organization", "gitlab-user-organization-2"]
---

# Organizations

> Source: https://docs.gitlab.com/user/organization · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Organizations: Add a user to an organization.

## Add a user to an organization

To add a user to an organization:

1. In the left sidebar, select **Organizations**.
1. From the dropdown list, select the organization you want to go to.
1. In the left sidebar, select **Manage organization**. The **Organization Admin** area opens.
1. Select **Organization overview** > **Users**.
1. Select **Invite organization user**.
1. In **GitLab usernames**, search for and select one or more users by username.
1. Under **Organization user type**, select one of the following:
   - **Organization regular user**: Grants a user access to groups and projects they are a member of.
   - **Organization administrator**: Grants access to all groups, projects, users, features, and the **Organization Admin** area.
1. Select **Invite**.

You can also add a user to an organization by adding them to a group or project in the organization.

## Manage organization administrator access

To change whether a user is an organization regular user or an organization administrator:

1. In the left sidebar, select **Organizations**.
1. From the dropdown list, select the organization you want to go to.
1. In the left sidebar, select **Manage organization**. The **Organization Admin** area opens.
1. Select **Organization overview** > **Users**.
1. Next to the user, select **Edit**.
1. Under **Organization user type**, select one of the following:
   - **Organization regular user**: Grants a user access to groups and projects they are a member of.
   - **Organization administrator**: Grants access to all groups, projects, users, features, and the **Organization Admin** area.
1. Select **Save changes**.

## Remove a user from an organization

When you remove a user from an organization, they are also removed from all groups
and projects in the organization.

To remove a user from an organization:

1. In the left sidebar, select **Organizations**.
1. From the dropdown list, select the organization you want to go to.
1. In the left sidebar, select **Manage organization**. The **Organization Admin** area opens.
1. Select **Organization overview** > **Users**.
1. Next to the user, select the vertical ellipsis ({{< icon name="ellipsis_v" >}}) > **Remove from organization**.
1. In the confirmation dialog, select **Remove**.

## Organization visibility

An organization is either public or private.
Internal visibility is not available for organizations.

| Visibility | Who can view the organization | Group and project visibility allowed |
|------------|-------------------------------|--------------------------------------|
| Public | Everyone | Public and private |
| Private | Organization users only | Private |

An organization cannot be more restrictive than the groups it contains.
For example, you cannot make an organization private while it holds a public group.

## Supported Markdown for organization description

The organization description field supports a limited subset of [GitLab Flavored Markdown](../markdown.md), including:

- [Emphasis](../markdown.md#emphasis)
- [Links](../markdown.md#links)
- [Superscripts / Subscripts](../markdown.md#superscripts-and-subscripts)
