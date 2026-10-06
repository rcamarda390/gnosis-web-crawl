---
title: "Groups: Schedule a group for deletion"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/group
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Groups: Schedule a group for deletion."
relates_to: ["gitlab-user-group", "gitlab-user-group-4", "gitlab-user-group-6"]
---

# Groups

> Source: https://docs.gitlab.com/user/group · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Groups: Schedule a group for deletion.

## Schedule a group for deletion

{{< history >}}

- [Moved](https://gitlab.com/groups/gitlab-org/-/work_items/17208) from GitLab Premium to GitLab Free in GitLab 18.0.

{{< /history >}}

By default, when you delete a group for the first time, it enters a pending deletion state.
Delete a group again to remove it immediately.

Prerequisites:

- You must have the Owner role for a group.
- If a group contains any projects, owners must be [allowed to delete projects](../../administration/settings/visibility_and_access_controls.md#restrict-project-deletion-to-administrators).

To delete a group and its contents:

1. In the top bar, select **Search or go to** and find your group.
1. On the group overview page, in the upper-right corner, select **Actions** ({{< icon name="ellipsis_v" >}}).
1. Select **Delete**.
1. On the confirmation dialog, enter the group path and select **Yes, delete group**.

You can also delete a group from the groups dashboard:

1. In the top bar, select **Search or go to** > **View all my groups**.
1. Select ({{< icon name="ellipsis_v" >}}) for the group you want to delete.
1. Select **Delete**.
1. On the confirmation dialog, enter the group path and select **Yes, delete group**.

This action adds a background job to schedule a group for deletion. On GitLab.com, the group is deleted after 30 days. On GitLab Self-Managed,
you can modify the retention period through the [instance settings](../../administration/settings/visibility_and_access_controls.md#deletion-protection).

When a group is scheduled for deletion, scheduled CI/CD pipelines stop running.

If the user who scheduled the group deletion loses access to the group (for example, by leaving the group, having their role downgraded, or being banned from the group) before the deletion occurs,
the deletion job instead restores the group, and the group is no longer scheduled for deletion.

## Schedule a group for deletion (cont. 1)

> [!warning]
> If the user who scheduled the group deletion regains Owner role or administrator access before the job runs, then the job removes the group permanently.

## Delete a group immediately

{{< history >}}

- [Moved](https://gitlab.com/groups/gitlab-org/-/work_items/17208) from GitLab Premium to GitLab Free in GitLab 18.0.

{{< /history >}}

If you don't want to wait, you can delete a group immediately.

Prerequisites:

- You must have the Owner role for a group.
- You have [scheduled the group for deletion](#schedule-a-group-for-deletion).

To permanently delete a group scheduled for deletion:

1. In the top bar, select **Search or go to** and find your group.
1. On the group overview page, in the upper-right corner, select **Actions** ({{< icon name="ellipsis_v" >}}).
1. Select **Delete permanently**.
1. On the confirmation dialog, enter the group path and select **Yes, delete group**.

This action deletes the group, its subgroups, projects, and all related resources, including issues and merge requests.

## Restore a group

To restore a group that is scheduled for deletion:

1. In the top bar, select **Search or go to** and find your group.
1. On the group overview page, in the upper-right corner, select **Actions** ({{< icon name="ellipsis_v" >}}).
1. Select **Restore**.

## Manage groups with the Actions menu

You can view a list of all your groups
and manage them with the **Actions** menu.

Prerequisites:

- All of the available actions, except leaving a group, require the Owner role.

To access the **Actions** menu for groups:

1. In the top bar, select **Search or go to** > **View all my groups**.
1. On the **Groups** page, find your group and select the **Actions** menu ({{< icon name="ellipsis_v" >}}).
1. Select an action.

The following actions are available, depending on the state of the group:

| Group state      | Actions available       |
| ---------------- | ----------------------- |
| Active           | **Edit**, **Archive**, **Transfer**, **Leave group**, **Delete** |
| Archived         | **Unarchive**, **Leave group**, **Delete** |
| Pending deletion | **Restore**, **Leave group** |
