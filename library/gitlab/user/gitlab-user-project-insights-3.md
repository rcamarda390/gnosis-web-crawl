---
title: "Insights: Parameters (cont. 1)"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/insights
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Insights: Parameters (cont. 1)."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-insights.md
  - by-subject/gitlab/user/gitlab-user-project-insights-2.md
  - by-subject/gitlab/user/gitlab-user-project-insights-4.md
---

# Insights

> Source: https://docs.gitlab.com/user/project/insights · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Insights: Parameters (cont. 1).

## Parameters (cont. 1)

```yaml
monthlyBugsCreated:
  title: "Monthly bugs created"
  description: "Open bugs created per month"
  type: bar
  query:
    data_source: issuables
    params:
      issuable_type: issue
      issuable_state: opened
      filter_labels:
        - bug
      collection_labels:
        - S1
        - S2
        - S3
        - S4
      group_by: week
      period_limit: 104
```

The legacy format without the data_source parameter is still supported:

```yaml
monthlyBugsCreated:
  title: "Monthly bugs created"
  description: "Open bugs created per month"
  type: bar
  query:
    issuable_type: issue
    issuable_state: opened
    filter_labels:
      - bug
    collection_labels:
      - S1
      - S2
      - S3
      - S4
    group_by: week
    period_limit: 104
```

##### query.data_source

Use data_source to define the data source that exposes the data.

Supported values:

- issuables: Exposes merge request or issue data.
- dora: Exposes DORA metrics.

##### issuable query parameters

###### query.params.issuable_type

Use query.params.issuable_type to define the type of issuable to create a chart for.

Supported values:

- issue: The chart displays issues' data.
- merge_request: The chart displays merge requests' data.

###### query.params.issuable_state

Use query.params.issuable_state to filter by the current state of the queried issuable.

By default, the opened state filter is applied.

Supported values:

- opened: Open issues or merge requests.
- closed: Closed issues or merge requests.
- locked: Issues or merge requests that have their discussion locked.
- merged: Merged merge requests.
- all: Issues or merge requests in all states.

###### query.params.filter_labels

Use query.params.filter_labels to filter by labels applied to the queried issuable.

By default, no label filter is applied. All defined labels must
be applied to the issuable for it to be selected.

Example:

## Parameters (cont. 2)

```yaml
monthlyBugsCreated:
  title: "Monthly regressions created"
  type: bar
  query:
    data_source: issuables
    params:
      issuable_type: issue
      issuable_state: opened
      filter_labels:
        - bug
        - regression
```

###### query.params.collection_labels

Use query.params.collection_labels to group issuables by the configured labels.
Grouping is not applied by default.

Example:

```yaml
weeklyBugsBySeverity:
  title: "Weekly bugs by severity"
  type: stacked-bar
  query:
    data_source: issuables
    params:
      issuable_type: issue
      issuable_state: opened
      filter_labels:
        - bug
      collection_labels:
        - S1
        - S2
        - S3
        - S4
```

###### query.group_by

- 180-day limit for charts without query.group_by [introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/267465) in GitLab 19.6 [with a feature flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named insights_query_limits. Disabled by default.

> [!flag]
> The availability of this feature is controlled by a feature flag.
> For more information, see the history.

Use query.group_by to define the X-axis of the chart.

Supported values:

- day: Group data per day.
- week: Group data per week.
- month: Group data per month.

Charts without query.group_by include only issuables created in the last 180 days.
This limit applies to every query.params.issuable_state, including closed and merged.

###### query.period_limit

- Maximum values [introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/267465) in GitLab 19.6 [with a feature flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named insights_query_limits. Disabled by default.

> [!flag]
> The availability of this feature is controlled by a feature flag.
> For more information, see the history.

Use query.period_limit to define how far back in time to query issuables (using the query.period_field).
