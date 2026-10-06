---
title: "Work items: Configure list display preferences"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/work_items
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Work items: Configure list display preferences."
relates_to: ["gitlab-user-work-items", "gitlab-user-work-items-2", "gitlab-user-work-items-4"]
---

# Work items

> Source: https://docs.gitlab.com/user/work_items · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Work items: Configure list display preferences.

## Configure list display preferences

{{< history >}}

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/393559) in GitLab 18.2.
- Support for issues [added](https://gitlab.com/gitlab-org/gitlab/-/issues/520791) in GitLab 18.7.

{{< /history >}}

Customize how work items are displayed on the list pages by showing or hiding specific metadata
fields and configuring view preferences.

GitLab saves your display preferences at different levels:

- **Fields**: Saved per namespace. You can have different field visibility settings for different
  groups and projects based on your workflow needs. For example, you can show assignee and labels
  in one group or project, but hide them in another.
- **Your preferences**: Saved globally across all projects and groups. This ensures consistent
  behavior for how you prefer to view work items.

To configure display preferences:

1. In the top bar, select **Search or go to** and find your group.
1. In the left sidebar, select **Plan** > **Work items**.
1. On the right of the filter bar, select **Display** ({{< icon name="preferences" >}}) to open the display preferences drawer.
1. Under **Fields**, turn on or turn off the metadata you want to display:
   - Status (for issues)
   - Assignee
   - Labels
   - Weight (for issues)
   - Milestone
   - Iteration (for issues)
   - Dates: Due dates and date ranges
   - Health: Health status indicators
   - Blocked/Blocking: Blocking relationship indicators
   - Comments: Comment counts
   - Popularity: Popularity metrics

   Fields you turn on appear under **Shown**. Fields you turn off appear under **Hidden**.
1. Optional. To search for a specific field, use the **Search fields** input.
1. Under **Your preferences**, turn on or turn off **Open items in side panel** to choose how
   work items open when you select them:
   - On (default): Items open in a drawer on the right side of the screen.
   - Off: Items open in a full page view.

Your preference is saved and remembered across all your sessions and devices.

## Work item Markdown reference

{{< history >}}

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/352861) in GitLab 18.1 [with a feature flag](../../administration/feature_flags/_index.md) named `extensible_reference_filters`. Disabled by default.
- [Generally available](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/197052) in GitLab 18.2. Feature flag `extensible_reference_filters` removed.

{{< /history >}}

You can reference work items in GitLab Flavored Markdown fields with `[work_item:123]`.
For more information, see [GitLab-specific references](../markdown.md#gitlab-specific-references).

## Work items in merge requests

{{< history >}}

- [Introduced](https://gitlab.com/groups/gitlab-org/plan-stage/-/work_items/456) in GitLab 18.11 [with a feature flag](../../administration/feature_flags/_index.md) named `mr_related_work_items`. Disabled by default.
- [Generally available](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/233554) in GitLab 19.0. Feature flag `mr_related_work_items` removed.

{{< /history >}}

When you reference a work item in a merge request description, it appears automatically in
the **Work items** widget in the merge request sidebar. The widget groups work items by how they are linked:

- **Closing**: Work items linked with a
  [closing pattern](../project/issues/managing_issues.md#closing-issues-automatically),
  such as `Closes #123`. These work items close automatically when the MR merges.
- **Mentioned**: Work items referenced in the description but not linked with a closing pattern,
  such as `Related to #456`. These work items are not closed when the MR merges.

If the widget contains more than two work items, it collapses by default. Select the widget
header to expand it. Select any work item to open it in a drawer.
