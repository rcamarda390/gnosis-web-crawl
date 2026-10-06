---
title: "Labels: Create a project label from an issue or merge request"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/labels
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Labels: Create a project label from an issue or merge request."
relates_to: ["gitlab-user-project-labels", "gitlab-user-project-labels-3"]
---

# Labels

> Source: https://docs.gitlab.com/user/project/labels · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Labels: Create a project label from an issue or merge request.

## Create a project label from an issue or merge request

{{< history >}}

- Minimum role to create a label [changed](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/169256) from Reporter to Planner in GitLab 17.7.

{{< /history >}}

You can also create a new project label from an issue or merge request.
Labels you create this way belong to the same project as the issue or merge request.

Prerequisites:

- You must have the Planner, Reporter, Developer, Maintainer, or Owner role for the project.

To do so:

1. View an issue or merge request.
1. In the right sidebar, in the **Labels** section, select **Edit**.
1. Select **Create project label**.
1. Fill in the name field. You can't specify a description if creating a label this way.
   You can add a description later by [editing the label](#edit-a-label).
1. Select a color by selecting from the available colors, or enter a hex color value for a specific color.
1. Select **Create**. Your label is created and selected.

## Create a group label

To create a group label:

1. In the top bar, select **Search or go to** and find your group.
1. In the left sidebar, select **Manage** > **Labels**.
1. Select **New label**.
1. In the **Title** text box, enter a short, descriptive name for the label. You
   can also use this text box to create [scoped, mutually exclusive labels](#scoped-labels).
1. Optional. In the **Description** text box, enter additional
   information about how and when to use this label.
1. Optional. Select a color by selecting from the available colors, or enter a hex color value for
   a specific color in the **Background color** text box.
1. Select **Create label**.

## Create a group label from an epic

{{< details >}}

- Tier: Premium, Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

{{< /details >}}

{{< history >}}

- Minimum role to create a group label [changed](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/169256) from Reporter to Planner in GitLab 17.7.

{{< /history >}}

You can also create a new group label from an epic.
Labels you create this way belong to the same group as the epic.

Prerequisites:

- You must have the Planner, Reporter, Developer, Maintainer, or Owner role for the group.

To do so:

1. View an epic.
1. In the right sidebar, in the **Labels** section, select **Edit**.
1. Select **Create group label**.
1. Fill in the name field. You can't specify a description if creating a label this way.
   You can add a description later by [editing the label](#edit-a-label).
1. Select a color by selecting from the available colors, or enter a hex color value for a specific color.
1. Select **Create**.

## Edit a label

{{< history >}}

- Minimum role to edit a label [changed](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/169256) from Reporter to Planner in GitLab 17.7.

{{< /history >}}

Prerequisites:

- You must have the Planner, Reporter, Developer, Maintainer, or Owner role for the project or group.

### Edit a project label

To edit a **project** label:

1. In the top bar, select **Search or go to** and find your project.
1. In the left sidebar, select **Manage** > **Labels**.
1. Next to the label you want to edit, select the vertical ellipsis ({{< icon name="ellipsis_v" >}}), and then select **Edit**.
1. Select **Save changes**.

### Edit a group label

To edit a **group** label:

1. In the top bar, select **Search or go to** and find your group.
1. In the left sidebar, select **Manage** > **Labels**.
1. Next to the label you want to edit, select the vertical ellipsis ({{< icon name="ellipsis_v" >}}), and then select **Edit**.
1. Select **Save changes**.
