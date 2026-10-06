---
title: "Free tier user and group limits"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/free_user_limit
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Free tier user and group limits."
relates_to: ["gitlab-user-free-user-limit-2"]
---

# Free tier user and group limits

> Source: https://docs.gitlab.com/user/free_user_limit · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Free tier user and group limits.

{{< details >}}

- Tier: Free
- Offering: GitLab.com

{{< /details >}}

If you're on the Free tier, the following user and group limits apply.

## Free user limit

You can add up to five users to newly created top-level namespaces with
private visibility on GitLab.com.

If the namespace was created before December 28, 2022, this user limit was
applied on June 13, 2023.

Top-level private namespaces with more than five users are placed in a read-only
state. These namespaces cannot write new data to any of the following:

- Repositories
- Git Large File Storage (LFS)
- Packages
- Registries.

For the full list of restricted actions, see [read-only namespaces](read_only_namespaces.md).

User limits do not apply to users in the Free tier of:

- GitLab.com, for:
  - Public top-level groups
  - Personal namespaces, because they are public by default
  - Paid tiers
  - The following [community programs](https://about.gitlab.com/community/):
    - GitLab for Open Source
    - GitLab for Education
    - GitLab for Startups
- [GitLab Self-Managed subscriptions](../subscriptions/manage_subscription.md)

For more information, you can [talk to an expert](https://page.gitlab.com/usage_limits_help.html).

## Top-level group limits

Accounts created after January 27, 2026 on the Free tier are limited to three top-level groups (group namespaces).
Your [personal namespace](namespace/_index.md#types-of-namespaces) does not count toward this limit.
This limit also applies to accounts that are on an Ultimate trial.

To create more groups, upgrade to a paid tier.

## Determine namespace user counts

Every unique user of a top-level namespace with private visibility counts towards
the five-user limit. This includes every user of a group, subgroup, and project
within a namespace.

For example, there are two groups, `example-1` and `example-2`.

The `example-1` group has:

- One group owner, `A`.
- One subgroup called `subgroup-1` with one member, `B`.
  - `subgroup-1` inherits `A` as a member from `example-1`.
- One project in `subgroup-1` called `project-1` with two members, `C` and `D`.
  - `project-1` inherits `A` and `B` as members from `subgroup-1`.

The namespace `example-1` has four unique members: `A`, `B`, `C`, and `D`, so
does not exceed the five-user limit.

The `example-2` group has:

- One group owner, `A`.
- One subgroup called `subgroup-2` with one member, `B`.
  - `subgroup-2` inherits `A` as a member from `example-2`.
- One project in `subgroup-2` called `project-2a` with two members, `C` and `D`.
  - `project-2a` inherits `A` and `B` as members from `subgroup-2`.
- One project in `subgroup-2` called `project-2b` with two members, `E` and `F`.
  - `project-2b` inherits `A` and `B` as members from `subgroup-2`.

The namespace `example-2` has six unique members: `A`, `B`, `C`, `D`, `E`, and `F`,
so it exceeds the five-user limit.

## Manage members in your group namespace

To help manage your Free user limit,
you can view and manage the total number of members across all projects and groups
in your namespace.

Prerequisites:

- You must have the Owner role for the group.

1. In the top bar, select **Search or go to** and find your group.
1. In the left sidebar, select **Settings** > **Usage quotas**.
1. To view all members, select the **Seats** tab.

On this page, you can view and manage all members in your namespace. For example,
to remove a member, select **Remove user**.
