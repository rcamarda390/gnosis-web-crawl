---
title: "Roadmap: Roadmap settings"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/group/roadmap
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Roadmap: Roadmap settings."
relates_to: ["gitlab-user-group-roadmap"]
---

# Roadmap

> Source: https://docs.gitlab.com/user/group/roadmap · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Roadmap: Roadmap settings.

## Roadmap settings

When you enable the roadmap settings sidebar, you can use it to refine epics shown in the roadmap.

You can configure the following:

- Select date range.
- Turn milestones on or off, and select whether to show all, group, subgroup, or
  project milestones.
- Show all, open, or closed epics.
- Turn progress tracking for child issues on or off and select whether
  to use issue weights or counts to calculate progress.
- Turn labels on or off.

The roadmap configuration settings aren't saved in user preferences, but are saved or
shared using URL parameters.

## Timeline duration

{{< history >}}

- [Moved](https://gitlab.com/gitlab-org/gitlab/-/issues/198062) from GitLab Ultimate to GitLab Premium in 12.9.

{{< /history >}}

## Date range presets

Roadmap provides these date range options, each with a predetermined timeline duration:

- **This quarter**: Includes the weeks present in the current quarter.
- **This year**: Includes the weeks or months present in the current year.
- **Within 3 years**: Includes the weeks, months, or quarters present both in
  the previous 18 months and the upcoming 18 months (three years in total).

## Layout presets

Depending on the selected [date range preset](#date-range-presets), the roadmap supports
these layout presets:

- **Quarters**: Available only when the **Within 3 years** date range is selected.
- **Months**: Available when either **This year** or **Within 3 years** date range is selected.
- **Weeks** (default): Available for all the date range presets.

## Quarters

![Timeline header showing quarters and months for 6 quarters, highlighting the time scale.](img/roadmap_timeline_quarters_v11_10.png)

In the **Quarters** preset, roadmap shows epics and milestones which have start or due dates
falling within the currently selected date range preset,
where today
is shown by the vertical red line in the timeline. The sub-headers underneath the quarter name on
the timeline header represent the month of the quarter.

## Months

![Timeline header showing months with weekly date markers beneath each month.](img/roadmap_timeline_months_v11_10.png)

In the **Months** preset, roadmap shows epics and milestones which have start or
due dates falling within or going through the currently selected date range
preset, where today is shown by the vertical red line in the timeline. The
sub-headers underneath the month name on the timeline header represent the date
on the start day (Sunday) of the week. This preset is selected by default.

## Weeks

![The Weeks date range preset on a roadmap.](img/roadmap_timeline_weeks_v11_11.png)

In the **Weeks** preset, roadmap shows epics and milestones which have start or due dates falling within
or going through the currently selected date range preset, where today
is shown by the vertical red line in the timeline. The sub-headers underneath the week name on
the timeline header represent the days of the week.

## Roadmap timeline bar

The timeline bar indicates the approximate position of an epic or milestone based on its start and
due dates.

## Blocked epics

{{< details >}}

- Tier: Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

{{< /details >}}

If an epic is [blocked by another epic](../epics/linked_epics.md#blocking-epics), an icon appears next to its title to indicate its blocked status.

When you hover over the blocked icon ({{< icon name="entity-blocked" >}}), a detailed information popover is displayed.

![The popover displaying detailed information about a blocked epic.](img/roadmap_blocked_icon_v15_5.png)
