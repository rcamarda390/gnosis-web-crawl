---
title: "Roadmap"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/group/roadmap
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Roadmap."
relates_to: ["gitlab-user-group-roadmap-2"]
---

# Roadmap

> Source: https://docs.gitlab.com/user/group/roadmap · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Roadmap.

{{< details >}}

- Tier: Premium, Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

{{< /details >}}

Epics in a group containing a start date or due date can be visualized in the form
of a timeline.

The roadmap in GitLab provides a high-level overview of the planned work and progress of epics and
milestones in a timeline view (that is, a Gantt chart).
Use the roadmap to visualize and communicate the strategic direction and dependencies of your projects.

The epic roadmap offers the following benefits:

- Aligns the team around a shared vision and goals.
- Assists long-term planning and resource allocation.
- Identifies potential blockers, dependencies, and risks early.
- Provides stakeholders with a clear understanding of the project's timeline and milestones.
- Helps track and update the project's progress.

## View the roadmap

To view the roadmap in a group:

1. In the top bar, select **Search or go to** and find your group.
1. In the left sidebar, select **Plan** > **Roadmap**.

The roadmap shows the epics and milestones in a
group, one of its subgroups, or a project in one of the groups.

On the epic bars, you can see each epic's title, progress, and completed weight percentage.
When you hover over an epic bar, a popover appears with the epic's title, start date, due date, and
weight completed.

You can expand epics that contain child epics to show their child epics in the roadmap.
You can select the chevron ({{< icon name="chevron-down" >}}) next to the epic title to expand and collapse the
child epics.

On top of the milestone bars, you can see their title. When you point to a
milestone bar or title, a popover appears with its title, start date, and due
date. You can also select the chevron ({{< icon name="chevron-down" >}}) next to the **Milestones**
heading to toggle the list of the milestone bars.

![The roadmap view with epics and milestones.](img/roadmap_view_v14_3.png)

From an epic, you can also [view the roadmap filtered to this epic's descendants](../../work_items/child_items.md#view-child-epics-on-a-roadmap).

## Sort and filter the roadmap

{{< history >}}

- Sorting by title, created date, and last updated date [introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/460492) in GitLab 17.0.

{{< /history >}}

> [!note]
> Filtering roadmaps by milestone might not be available to you. Be sure to review this section's history for details.

When you want to explore a roadmap, there are several ways to make it easier by sorting epics or
filtering them by what's important for you.

In the Roadmap view, you can sort epics by:

- Start date
- Due date
- Title
- Created date
- Last updated date

Each option contains a button that toggles the sort order between **ascending**
and **descending**. The sort option and order persist when browsing epics, including
the [epics list view](../epics/_index.md).

In the Roadmap view, you can also filter by the epics':

- Author
- Label
- Milestone
- [Confidentiality](../epics/manage_epics.md#make-an-epic-confidential)
- Epic
- Your Reaction
- Groups

![Filtering a GitLab epics roadmap by 'Documentation Update' label, showing additional filter options in the dropdown .](img/roadmap_filters_v13_11.png)

From an epic, you can also [view the roadmap filtered to this epic's descendants](../../work_items/child_items.md#view-child-epics-on-a-roadmap).

## Improve the performance of the roadmap

If your group contains a lot of epics, using filters can reduce the time your roadmap takes to load.
Filtering the roadmap reduces the amount of data the roadmap contains. Reducing
the data in the roadmap can also make it easier for you to find the information you're looking for.

In particular, filtering based on labels can result in a significant performance improvement.

After you set the filters you want to apply, you can save the URL as bookmark in your
browser.
In the future, you can quickly load the filtered roadmap using the bookmark.
