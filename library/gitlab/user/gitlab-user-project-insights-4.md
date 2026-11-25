---
title: "Insights: Parameters (cont. 3)"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/insights
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Insights: Parameters (cont. 3)."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-insights.md
  - by-subject/gitlab/user/gitlab-user-project-insights-3.md
  - by-subject/gitlab/user/gitlab-user-project-insights-5.md
---

# Insights

> Source: https://docs.gitlab.com/user/project/insights · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Insights: Parameters (cont. 3).

## Parameters (cont. 3)

The unit is related to the value defined in query.group_by. For example, if you
defined query.group_by: 'day', and query.period_limit: 365, the chart displays data from the last 365 days.

By default, default values are applied depending on the query.group_by
you defined.
The maximum value is three years.
If query.period_limit is greater than the maximum, the chart displays an error.

| query.group_by | Default value | Maximum value |
| ---------------- | ------------- | ------------- |
| day            | 30            | 1095          |
| week           | 12            | 156           |
| month          | 12            | 36            |

##### query.period_field

Use query.period_field to define the timestamp field by which to group issuables.

Supported values:

- created_at (default): Group data using the created_at field.
- closed_at: Group data using the closed_at field (for issues only).
- merged_at: Group data using the merged_at field (for merge requests only).

The period_field is automatically set to:

- closed_at if query.issuable_state is closed
- merged_at if query.issuable_state is merged
- created_at otherwise

> [!note]
> Until [this bug](https://gitlab.com/gitlab-org/gitlab/-/issues/26911) is resolved,
> you might see created_at in place of merged_at. created_at is used instead.

##### DORA query parameters

Use DORA-specific queries with the dora data source to create a DORA chart definition.

Example:

## Parameters (cont. 4)

```yaml
dora:
  title: "DORA charts"
  charts:
    - title: "DORA deployment frequency"
      type: bar # or line
      query:
        data_source: dora
        params:
          metric: deployment_frequency
          group_by: day
          period_limit: 10
      projects:
        only:
          - 38
    - title: "DORA lead time for changes"
      description: "DORA lead time for changes"
      type: bar
      query:
        data_source: dora
        params:
          metric: lead_time_for_changes
          group_by: day
          environment_tiers:
            - staging
          period_limit: 30
```

###### query.metric

Use query.metric to define the [DORA metrics](https://docs.gitlab.com/api/dora/metrics.md#the-value-field) to query.

Supported values:

- deployment_frequency (default)
- lead_time_for_changes
- time_to_restore_service
- change_failure_rate

###### query.group_by

Use query.group_by to define the X-axis of your chart.

Supported values:

- day (default): Group data per day.
- month: Group data per month.

###### query.period_limit

Use query.period_limit to define how far the metrics are queried in the past (default: 15). The maximum period is 180 days or 6 months.

###### query.environment_tiers

Use query.environment_tiers to define an array of environments to include the calculation.

Supported values:

- production(default)
- staging
- testing
- development
- other

#### projects

Use projects to limit where issuables are queried from:

- If .gitlab/insights.yml is used for a group's insights, use projects to define the projects from which to query issuables. By default, all projects under the group are used.
- If .gitlab/insights.yml is used for a project's insights, specifying other projects does not yield results. By default, the project is used.

##### projects.only
