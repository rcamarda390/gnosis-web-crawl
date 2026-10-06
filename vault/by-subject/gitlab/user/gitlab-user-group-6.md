---
title: "Groups: Request access to a group"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/group
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Groups: Request access to a group."
relates_to: ["gitlab-user-group", "gitlab-user-group-5", "gitlab-user-group-7"]
---

# Groups

> Source: https://docs.gitlab.com/user/group · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Groups: Request access to a group.

## Request access to a group

As a user, you can request to be a member of a group, if an administrator allows it.

1. In the top bar, select **Search or go to** > **View all my groups**.
1. In the upper right, select **Explore groups**.
1. In the **Search** text box, enter the name of the group you want to join.
1. In the search results, select the name of the group.
1. On the group page, under the group name, select **Request access**.

Up to ten of the most recently active group owners receive an email with your request.
Any group owner can approve or decline the request.

If you change your mind before your request is approved, select
**Withdraw access request**.

## View group members

To view members of a group:

1. In the top bar, select **Search or go to** and find your group.
1. In the left sidebar, select **Manage** > **Members**.

A table displays the member's:

- **Account** name and username.
- **Source** of their [membership](../project/members/_index.md#membership-types).
  Group members with multiple sources show up twice in the **Members** table, and are counted as separate members.
  Group members with elevated roles, like Owner or Maintainer, override less restrictive roles in descendant groups and projects.
  For example, a group member with the Owner role can be directly assigned the Developer role in a descendant subgroup or project.
  However, because the member is also assigned the Owner role, they have Owner-scoped permissions. [Issue 502458](https://gitlab.com/gitlab-org/gitlab/-/work_items/502458)
  proposes a change to this behavior where a member's source displays the highest effective role.
- [**Role**](../project/members/_index.md#which-roles-you-can-assign) in the group.
- **Expiration** date of their group membership.
- **Activity** related to their account.

To view all namespace members (and their respective occupied seats), in the top-level namespace, [view the **Usage quotas** page](../../subscriptions/manage_seats.md#view-seat-usage).

## Filter and sort members in a group

To find members in a group, you can sort, filter, or search.

## Filter a group

Filter a group to find members. By default, all members in the group and subgroups are displayed.

In lists of group members, entries can display the following badges:

- **SAML**, to indicate the member has a [SAML account](saml_sso/_index.md) connected to them.
- **Enterprise**, to indicate that the member of the top-level group is an [enterprise user](../enterprise_user/_index.md).

1. In the top bar, select **Search or go to** and find your group.
1. In the left sidebar, select **Manage** > **Members**.
1. Above the list of members, in the **Filter members** text box, enter your search criteria. To view:
   - Direct members of the group, select **Membership = Direct**.
   - Inherited, shared, and inherited shared members of the group, select **Membership = Indirect**.
   - Members with two-factor authentication enabled or disabled, select **2FA = Enabled** or **2FA = Disabled**.
   - Members of the top-level group who are [enterprise users](../enterprise_user/_index.md), select **Enterprise = true**.

## Search a group

You can search for members by name, username, or [public email](../profile/_index.md#set-your-public-email).

1. In the top bar, select **Search or go to** and find your group.
1. In the left sidebar, select **Manage** > **Members**.
1. Above the list of members, in the **Filter members** box, enter search criteria.
1. To the right of the **Filter members** box, select the magnifying glass ({{< icon name="search" >}}).

## Sort members in a group

You can sort members by **Account**, **Access granted**, **Role**, or **Last sign-in**.

1. In the top bar, select **Search or go to** and find your group.
1. In the left sidebar, select **Manage** > **Members**.
1. Above the list of members, in the upper-right corner, from the **Account** list, select
   the criteria to filter by.
1. To switch the sort between ascending and descending, to the right of the **Account** list, select the
   arrow ({{< icon name="sort-lowest" >}} or {{< icon name="sort-highest" >}}).
