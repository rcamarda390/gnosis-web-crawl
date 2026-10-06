---
title: "Labels: Delete a label"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/labels
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Labels: Delete a label."
relates_to: ["gitlab-user-project-labels", "gitlab-user-project-labels-2", "gitlab-user-project-labels-4"]
---

# Labels

> Source: https://docs.gitlab.com/user/project/labels · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Labels: Delete a label.

## Delete a label

{{< history >}}

- Minimum role to delete a label [changed](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/169256) from Reporter to Planner in GitLab 17.7.

{{< /history >}}

> [!warning]
> If you delete a label, it is permanently deleted. All references to the label are removed from the
> system and you cannot undo the deletion.

Prerequisites:

- You must have the Planner, Reporter, Developer, Maintainer, or Owner role for the project.

### Delete a project label

To delete a **project** label:

1. In the top bar, select **Search or go to** and find your project.
1. In the left sidebar, select **Manage** > **Labels**.
1. Next to **Subscribe**, select ({{< icon name="ellipsis_v" >}}), and then select **Delete**.

### Delete a group label

To delete a **group** label:

1. In the top bar, select **Search or go to** and find your group.
1. In the left sidebar, select **Manage** > **Labels**.
1. Either:

   - Next to **Subscribe**, select ({{< icon name="ellipsis_v" >}}).
   - Next to the label you want to edit, select **Edit** ({{< icon name="pencil" >}}).

1. Select **Delete**.

## Archived labels

{{< history >}}

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/4233) in GitLab 18.3 [with a feature flag](../../administration/feature_flags/_index.md) named `labels_archive`. Disabled by default.
- [Changed](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/211744) flag `labels_archive` so it can be turned on and off for a group in GitLab 18.7.
- [Generally available](https://gitlab.com/gitlab-org/gitlab/-/issues/556700) in GitLab 18.11. Feature flag `labels_archive` removed.

{{< /history >}}

You can archive labels that are no longer actively used but need to be preserved
for historical perspective and search purposes.

For example, you might archive
release labels like `Q4-25` after a release is complete, keeping them available
for searches while removing them from the label selection dropdown list.

When you archive a label:

- The label is hidden from the label selection dropdown list in issues, merge requests, and epics.
- The label remains visible on existing issues, merge requests, and epics where it was previously assigned.
- You can still search for the label and view historical data.
- The label appears in a separate **Archived** tab on the **Labels** page.

## Archive a label

Prerequisites:

- You must have the Planner, Reporter, Developer, Maintainer, or Owner role for the project or group.

To archive a label:

1. In the top bar, select **Search or go to** and find your project or group.
1. In the left sidebar, select **Manage** > **Labels**.
1. Next to the label you want to archive, select **Edit** ({{< icon name="pencil" >}}).
1. Select the **Archived** checkbox.
1. Select **Save changes**.

The label is archived and [deprioritized](#set-label-priority).

## View archived labels

To view archived labels:

1. In the top bar, select **Search or go to** and find your project or group.
1. In the left sidebar, select **Manage** > **Labels**.
1. Go to the labels page for your project or group.
1. Select **Archived**.

## Unarchive a label

Prerequisites:

- You must have the Planner, Reporter, Developer, Maintainer, or Owner role for the project or group.

To unarchive a label:

1. In the top bar, select **Search or go to** and find your project.
1. In the left sidebar, select **Manage** > **Labels**.
1. Select **Archived**.
1. Next to the label you want to unarchive, select **Edit** ({{< icon name="pencil" >}}).
1. Clear the **Archived** checkbox.
1. Select Save changes.
