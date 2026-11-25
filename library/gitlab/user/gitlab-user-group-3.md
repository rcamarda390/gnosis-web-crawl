---
title: "Groups: Group visibility"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/group
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Groups: Group visibility."
relates_to:
  - by-subject/gitlab/user/gitlab-user-group.md
  - by-subject/gitlab/user/gitlab-user-group-2.md
  - by-subject/gitlab/user/gitlab-user-group-4.md
---

# Groups

> Source: https://docs.gitlab.com/user/group · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Groups: Group visibility.

## Group visibility

Like projects, a group can be configured to be visible to:

- Anonymous users.
- All authenticated users.
- Only explicit group members.

The restriction for [visibility levels](https://docs.gitlab.com/administration/settings/visibility_and_access_controls.md#restrict-visibility-levels)
on the application setting level also applies to groups. If set to internal, the explore page is
empty for anonymous users. The group page has a visibility level icon.

Users cannot create a subgroup or project with a higher visibility level than that of
the immediate parent group.

## Explore groups

To explore all public or internal groups:

1. In the top bar, select Search or go to.
1. From the dropdown, select Explore.
1. In the left sidebar, select Groups.

## View groups you are a member of

- Member tab [introduced](https://gitlab.com/groups/gitlab-org/-/work_items/13781) in GitLab 18.2 [with a feature flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named your_work_groups_vue. Disabled by default.
- [Generally available](https://gitlab.com/gitlab-org/gitlab/-/issues/542790) in GitLab 18.3. Feature flag your_work_groups_vue removed.

To view groups where you have direct or indirect membership:

1. In the top bar, select Search or go to.
1. From the dropdown, select View all my groups.

This page shows groups that you are a member of through:

- Membership of a subgroup's parent group.
- Direct or inherited membership of a project in the group or subgroup.

## View inactive groups

- [Introduced](https://gitlab.com/groups/gitlab-org/-/work_items/13781) Inactive tab in GitLab 18.2 [with a feature flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named your_work_groups_vue. Disabled by default.
- [Generally available](https://gitlab.com/gitlab-org/gitlab/-/issues/542790) in GitLab 18.3. Feature flag your_work_groups_vue removed.
- [Introduced](https://gitlab.com/groups/gitlab-org/-/work_items/13781) Inactive tab on the Explore groups page in GitLab 18.8 [with a feature flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named explore_groups_vue. Disabled by default.
- [Generally available](https://gitlab.com/gitlab-org/gitlab/-/issues/585432) in GitLab 18.11. Feature flag explore_groups_vue removed.

A group is inactive when it is either pending deletion or it has been archived.

To view all inactive groups:

1. In the top bar, select Search or go to.
1. From the dropdown, select either:
   - View all my groups to filter groups you are a member of.
   - Explore to filter public or internal groups.
1. Select the Inactive tab.

Each inactive group in the list displays a badge to indicate that the group is either
archived or pending deletion.

If the group is pending deletion, the list also shows:

- The time the group is scheduled for final deletion.
- A Restore action. When you restore a group:
  - The Pending deletion label is removed. The group is no longer scheduled for deletion.
  - The group is removed from the Inactive tab.

## View a group

- Accessing the group with the group ID was [Introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/165889) in GitLab 17.5.

The group overview page displays information about the group and its members, subgroups, and projects, such as:

- Group description
- Recent activity
- Number of merge requests and issues created
- Number of members added
- Subgroups and projects
- Shared projects
- Archived projects

To view a group:

- In the top bar, select Search or go to and find your group.

You can search for the subgroups and projects of the group
and sort them in ascending or descending order.

You can access a group by using its ID instead of its name at https://gitlab.example.com/-/g/<id>.
For example, if your group example-group has an ID 123456, you can access the group either at
https://gitlab.example.com/example-group or https://gitlab.example.com/-/g/123456.

## Find the Group ID

You might need the group ID if you want to interact with it using the [GitLab API](https://docs.gitlab.com/api/_index.md).

To find the Group ID:

1. In the top bar, select Search or go to and find your group.
1. On the Group overview page, in the upper-right corner, select Actions .
1. Select Copy Group ID.
