---
title: "Merge requests: View merge requests"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/merge_requests
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Merge requests: View merge requests."
relates_to: ["gitlab-user-project-merge-requests", "gitlab-user-project-merge-requests-3"]
---

# Merge requests

> Source: https://docs.gitlab.com/user/project/merge_requests · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Merge requests: View merge requests.

## View merge requests

You can view merge requests for your project, group, or yourself.

{{< tabs >}}

{{< tab title="For yourself" >}}

To view all merge requests that require your participation, use one of the following:

- Keyboard shortcut: <kbd>Shift</kbd>+<kbd>M</kbd>
- In the left sidebar, select **Merge requests**.
- In the top bar, select **Search or go to**. From the dropdown list, select **Merge requests**.

{{< /tab >}}

{{< tab title="For a project" >}}

To view all merge requests for a project:

1. In the top bar, select **Search or go to** and find your project.
1. In the left sidebar, select **Code** > **Merge requests**.

Or, to use a keyboard shortcut, press <kbd>g</kbd>+<kbd>m</kbd>.

{{< /tab >}}

{{< tab title="For all projects in a group" >}}

To view merge requests for all projects in a group:

1. In the top bar, select **Search or go to** and find your group.
1. In the left sidebar, select **Code** > **Merge requests**.

If your group contains subgroups, this view also displays merge requests from the subgroup projects.

{{< /tab >}}

{{< tab title="For a file" >}}

When you view a file in your repository, GitLab shows a badge with the number of open merge requests
that target the current branch and modify the file. The badge helps you identify files that have pending changes.

The availability of this feature is controlled by a feature flag.
For more information, see [view open merge requests for a file](../repository/files/_index.md#view-open-merge-requests-for-a-file).

To view the open merge requests for a file:

1. In the top bar, select **Search or go to** and find your project.
1. Go to the file you want to view.
1. In the upper right of the screen, next to the filename, look for the green badge with the number
   of {{< icon name="merge-request-open" >}} **Open** merge requests.
1. Select the badge to see a list of open merge requests created in the past 30 days.
1. Select any merge request in the list to go to that merge request.

{{< /tab >}}

## View merge requests (cont. 1)

{{< /tabs >}}

## Subscribe to an RSS feed of the merge request list

To subscribe to an RSS feed of a project's merge request list:

1. In the top bar, select **Search or go to** and find your project.
1. In the left sidebar, select **Code** > **Merge requests**.
1. In the upper-right corner, select **Actions** ({{< icon name="ellipsis_v" >}}) > **Subscribe to RSS feed**.

To subscribe to an RSS feed of a group's merge request list, follow the same steps. In the top
bar, select **Search or go to** and find your group instead of a project.

The feed URL contains a [feed token](../../../security/tokens/_index.md#feed-token) that
authenticates you as the feed reader.
