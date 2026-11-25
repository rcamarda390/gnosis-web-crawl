---
title: "Organizations: Organization URLs"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/organization
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Organizations: Organization URLs."
relates_to:
  - by-subject/gitlab/user/gitlab-user-organization.md
  - by-subject/gitlab/user/gitlab-user-organization-3.md
---

# Organizations

> Source: https://docs.gitlab.com/user/organization · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Organizations: Organization URLs.

## Organization URLs

Organization pages, such as the overview and dashboards, are addressed under /o/<organization-path>/.
For example, https://gitlab.example.com/o/my-org/-/overview.

Groups and projects keep their own URLs, also after you transfer them into an organization.
Links to a group, project or user profile in the form /o/<organization-path>/<path> redirect to that URL.

Because o is a reserved path, no top-level group can use o as its path.

The default organization is an exception to this URL scheme.
Its content stays on unscoped URLs.

## The default organization

Every GitLab instance has one default organization.
Every account starts in the default organization.
The default organization cannot be deleted.

You leave the default organization when your top-level group moves into an organization of your own.

## User types and permissions

An organization has two user types, organization administrator and organization regular user.

A user type describes a person's relationship to the organization.
For an organization regular user, group and project roles govern access to groups and projects.
Organization administrators have full access to all groups and projects inside the organization.

The following table lists the actions available to each user type:

| Action | Organization administrator | Organization regular user |
|--------|----------------------------|-------------------|
| View the organization | Yes | Yes |
| Create a group | Yes | Yes |
| Update the organization | Yes | No |
| Access the Organization Admin area | Yes | No |
| View organization users | Yes | No |
| Manage organization membership | Yes | No |
| Manage integration defaults | Yes | No |
| Transfer a top-level group into the organization | Yes | No |
| Leave the organization | Yes | Yes |
| Purchase organization-scoped products | Yes | No |
| Assign organization product roles | Yes | No |
| Manage all groups and projects[^owner-role] | Yes | No |

[^owner-role]: Organization administrators implicitly have the Owner role in all groups and projects
    in the organization. They don't appear in the group or project members list.

### Group and project roles

Inside an organization, [default roles and permissions](https://docs.gitlab.com/permissions.md#default-roles)
still control access to groups and projects.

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

1. In the upper-right corner, select Admin.
1. Select Organizations.

## Manage organization membership

Use the Organization Admin area to add organization users, change their user type, and remove them.

Prerequisites:

- Organization administrator access.
