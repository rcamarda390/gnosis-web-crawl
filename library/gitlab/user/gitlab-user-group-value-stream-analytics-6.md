---
title: "Value stream analytics: View value stream analytics"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/group/value_stream_analytics
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Value stream analytics: View value stream analytics."
relates_to:
  - by-subject/gitlab/user/gitlab-user-group-value-stream-analytics.md
  - by-subject/gitlab/user/gitlab-user-group-value-stream-analytics-5.md
  - by-subject/gitlab/user/gitlab-user-group-value-stream-analytics-7.md
---

# Value stream analytics

> Source: https://docs.gitlab.com/user/group/value_stream_analytics · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Value stream analytics: View value stream analytics.

## View value stream analytics

- Start date of a custom date range [limited](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/268047) to the last two years in GitLab 19.6.

Prerequisites:

- You must have the Reporter, Developer, Maintainer, or Owner role.
- You must create a custom value stream. Value stream analytics only shows custom value streams created for your group or project.

To view value stream analytics for your group or project:

1. In the top bar, select Search or go to and find your project or group.
1. In the left sidebar, select Analyze > Value stream analytics.
1. To view metrics for a particular stage, select a stage below the Filter results text box.
1. Optional. Filter the results:
   1. Select the Filter results text box.
   1. Select a parameter.
   1. Select a value or enter text to refine the results.
   1. To view metrics in a particular date range, from the dropdown list select a predefined date range or the Custom option. With the Custom option selected:

      - In the From field, select a start date.
        The start date must be within the last two years.
      - In the To field, select an end date.

      The charts and list display workflow items created during the date range.
1. Optional. Sort results by ascending or descending:
   - To sort by most recent or oldest workflow item, select the Last event header.
   - To sort by most or least amount of time spent in each stage, select the Duration header.

A badge next to the workflow items table header shows the number of workflow items that
completed during the selected stage.

The table shows a list of related workflow items for the selected stage. Based on the stage you select, this can be:

- Issues
- Merge requests

> [!note]
> The end date for each predefined date range is the current day, and is included in the number of days selected. For example, the start date for Last 30 days is 29 days prior to the current day for a total of 30 days.

## Data filters

You can filter value stream analytics to view data that matches specific criteria. The following filters are supported:

- Date range
- Project
- Assignee
- Author
- Milestone
- Label

## View lifecycle and DORA metrics

Prerequisites:

- To view deployment metrics, you must have a
  production environment configured.

To view lifecycle metrics:

1. In the top bar, select Search or go to and find your project or group.
1. In the left sidebar, select Analyze > Value stream analytics.
   Lifecycle metrics display below the Filter results text box.
1. Optional. Filter the results:
   1. Select the Filter results text box.
      Based on the filter you select, the dashboard automatically aggregates lifecycle metrics and displays the status of the value stream.
   1. Select a parameter.
   1. Select a value or enter text to refine the results.
   1. To adjust the date range, up to a maximum of 180 days:
      - In the From field, select a start date.
      - In the To field, select an end date.

To view the [value stream dashboard](by-subject/gitlab/user/gitlab-user-analytics-value-streams-dashboard.md) and [DORA metrics](by-subject/gitlab/user/gitlab-user-analytics-dora-metrics.md):

1. In the top bar, select Search or go to and find your project or group.
1. In the left sidebar, select Analyze > Value stream analytics.
1. Below the Filter results text box, in the Lifecycle metrics row, select Value stream dashboard (DORA).
1. Optional. To open the new page, append this path /analytics/dashboards/value_streams_dashboard to the group URL
   (for example, https://gitlab.com/groups/gitlab-org/-/analytics/dashboards/value_streams_dashboard).
