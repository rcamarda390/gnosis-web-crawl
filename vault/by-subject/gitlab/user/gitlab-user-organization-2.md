---
title: "Organizations: User types and permissions"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/organization
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Organizations: User types and permissions."
relates_to: ["gitlab-user-organization", "gitlab-user-organization-3"]
---

# Organizations

> Source: https://docs.gitlab.com/user/organization · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Organizations: User types and permissions.

## User types and permissions

An organization has two user types, organization administrator and organization regular user.

A user type describes a person's relationship to the organization.
For an organization regular user, group and project roles govern access to groups and projects.
Organization administrators have full access to all groups and projects inside the organization.

The following table lists the actions available to each user type:

| Action | Organization administrator | Organization regular user |
|--------|----------------------------|-------------------|
| View the organization | {{< yes >}} | {{< yes >}} |
| Create a group | {{< yes >}} | {{< yes >}} |
| Update the organization | {{< yes >}} | {{< no >}} |
| Access the **Organization Admin** area | {{< yes >}} | {{< no >}} |
| View organization users | {{< yes >}} | {{< no >}} |
| Manage organization membership | {{< yes >}} | {{< no >}} |
| Transfer a top-level group into the organization | {{< yes >}} | {{< no >}} |
| Leave the organization | {{< yes >}} | {{< yes >}} |
| Purchase organization-scoped products | {{< yes >}} | {{< no >}} |
| Assign organization product roles | {{< yes >}} | {{< no >}} |

### Group and project roles

Inside an organization, [default roles](../permissions.md#default-roles) still control access
to groups and projects.

When a top-level group transfers into an organization, its group and project members
become organization users.
They keep their pre-existing roles and permissions.

## Instance and organization administrators

Instance administrators can manage every organization on the instance.
When an instance administrator and an organization administrator take conflicting actions,
the instance administrator's action takes precedence.

Organization administrators manage their own organization without an instance administrator.
Each organization must have at least one organization administrator.
You cannot remove the last organization administrator or change their user type.

| Administrator              | Scope                      | On GitLab.com               | On GitLab Self-Managed                                  |
|----------------------------|----------------------------|-----------------------------|---------------------------------------------------------|
| Instance administrator     | The entire GitLab instance | An internal GitLab team member        | Often the same person as the organization administrator |
| Organization administrator | One organization           | A user in your organization | Often the same person as the instance administrator     |

### View organizations

View organizations in your GitLab instance.

Prerequisites:

- Instance administrator access.

To view all organizations:

1. In the upper-right corner, select **Admin**.
1. Select **Organizations**.

## Manage organization membership

Use the **Organization Admin** area to add organization users, change their user type, and remove them.

Prerequisites:

- Organization administrator access.

## View organization users

To view the users in your organization:

1. In the left sidebar, select **Organizations**.
1. From the dropdown list, select the organization you want to go to.
1. In the left sidebar, select **Manage organization**. The **Organization Admin** area opens.
1. Select **Organization overview** > **Users**.
