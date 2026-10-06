---
title: "Control GitLab Duo availability"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/gitlab_duo/turn_on_off
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Control GitLab Duo availability."
relates_to: ["gitlab-user-gitlab-duo-turn-on-off-2"]
---

# Control GitLab Duo availability

> Source: https://docs.gitlab.com/user/gitlab_duo/turn_on_off · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Control GitLab Duo availability.

{{< details >}}

- Tier: Premium, Ultimate
- Add-on: GitLab Duo Core, Pro, or Enterprise
- Offering: GitLab.com, GitLab Self-Managed

{{< /details >}}

GitLab Duo is on by default.
GitLab Duo includes a [set of features](feature_summary.md).

You can turn GitLab Duo on or off:

- On GitLab.com: For top-level groups, other groups or subgroups, and projects.
- On GitLab Self-Managed: For instances, groups or subgroups, and projects.
- On GitLab Dedicated: Administrators can also lock specific subgroups to **Always off**
  so that users with the Owner role cannot enable GitLab Duo in those subgroups.

## Lock GitLab Duo on

{{< history >}}

- [Introduced](https://gitlab.com/groups/gitlab-org/-/work_items/21844) in GitLab 19.1.

{{< /history >}}

Turn GitLab Duo on for all users, regardless of group or project settings.

When you set GitLab Duo availability to **Always on**,
experiment and beta features are not automatically turned on.
To use experiment and beta features, you must
[turn them on separately](#turn-on-beta-and-experimental-features).

{{< tabs >}}

{{< tab title="On GitLab.com" >}}

Prerequisites:

- The Owner role for the top-level group.

To lock GitLab Duo on for a top-level group:

1. In the top bar, select **Search or go to** and find your top-level group.
1. In the left sidebar, select **Settings** > **GitLab Duo**.
1. Select **Change configuration**.
1. Under **GitLab Duo availability**, select **Always on**.
1. Select **Save changes**.

GitLab Duo is locked on for all subgroups and projects.
Users with the Owner role for a subgroup or project cannot turn GitLab Duo off.

{{< /tab >}}

{{< tab title="On GitLab Self-Managed" >}}

Prerequisites:

- Administrator access.
- An instance with one of the following:
  - An active GitLab Duo Pro, Enterprise, or Self-Hosted add-on with a paid license.
  - Active GitLab Credits.

To lock GitLab Duo on for an instance:

1. In the upper-right corner, select **Admin**.
1. In the left sidebar, select **GitLab Duo**.
1. Select **Change configuration**.
1. Under **GitLab Duo availability**, select **Always on**.
1. Select **Save changes**.

GitLab Duo is locked on for all groups, subgroups, and projects.
Users with the Owner role for a group, subgroup, or project cannot turn GitLab Duo off.

{{< /tab >}}

{{< /tabs >}}

## Lock GitLab Duo off for selected subgroups

{{< details >}}

- Tier: Ultimate
- Offering: GitLab Dedicated, GitLab Dedicated for Government

{{< /details >}}

{{< history >}}

- [Introduced](https://gitlab.com/groups/gitlab-org/-/work_items/22389) in GitLab 19.2.

{{< /history >}}

As a GitLab Dedicated administrator, you can lock specific subgroups to
**Always off** for GitLab Duo and GitLab Duo Agent Platform.
Users with the Owner role in those subgroups cannot enable GitLab Duo,
while other subgroups remain under owner control.

The lock applies to the subgroup and all its descendant groups and projects.
Users with the Owner role for the subgroup or its descendants cannot change this setting.
Affected owners see a message that GitLab Duo is locked by a parent group.

Only one lock can exist in any chain of ancestor and descendant groups.
When you lock a subgroup:

- If an ancestor group already has a lock, the lock is not applied.
  You must [clear the lock](#clear-the-lock-for-a-subgroup) from the ancestor group first.
- If one or more descendant subgroups already have admin locks, you are prompted to confirm.
  When you confirm, the locks on those descendant subgroups are cleared,
  and the lock is applied to the subgroup you selected.

## Lock a subgroup

Prerequisites:

- Administrator access on a GitLab Dedicated instance.

To lock GitLab Duo off for a subgroup:

1. In the upper-right corner, select **Admin**.
1. In the left sidebar, select **GitLab Duo**.
1. In the **GitLab Duo Core** section, select **Change configuration**.
1. In the **Group Duo availability** section, select **Show groups**, then find the subgroup.
1. In the row for the subgroup, under **GitLab Duo availability**, select **Always off**.
