---
title: "Value stream dashboard: Customize dashboard panels (cont. 2)"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/analytics/value_streams_dashboard
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Value stream dashboard: Customize dashboard panels (cont. 2)."
relates_to:
  - by-subject/gitlab/user/gitlab-user-analytics-value-streams-dashboard.md
  - by-subject/gitlab/user/gitlab-user-analytics-value-streams-dashboard-4.md
  - by-subject/gitlab/user/gitlab-user-analytics-value-streams-dashboard-6.md
---

# Value stream dashboard

> Source: https://docs.gitlab.com/user/analytics/value_streams_dashboard · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Value stream dashboard: Customize dashboard panels (cont. 2).

## Customize dashboard panels (cont. 2)

```yaml
# version - The latest version of the analytics dashboard schema
version: '2'

# title - Change the title of the value stream dashboard.
title: 'Custom Dashboard title'

# description - Change the description of the value stream dashboard. [optional]
description: 'Custom description'

# panels - List of panels that contain panel settings.
#   title - Change the title of the panel.
#   visualization - The type of visualization to be rendered
#   gridAttributes - The size and positioning of the panel
#   queryOverrides.namespace - The Group or Project path to use for the chart panel
#   queryOverrides.filters.includeMetrics - Shows rows by metric ID in the table panel.
panels:
  - title: 'Group usage overview'
    visualization: namespace_metadata
    gridAttributes:
      yPos: 0
      xPos: 0
      height: 4
      width: 12
  - title: 'Groups'
    visualization: groups_count
    gridAttributes:
      yPos: 4
      xPos: 0
      height: 4
      width: 4
  - title: 'Issues'
    visualization: issues_count
    gridAttributes:
      yPos: 4
      xPos: 4
      height: 4
      width: 4
  - title: 'Merge requests'
    visualization: merge_requests_count
    gridAttributes:
      yPos: 4
      xPos: 8
      height: 4
      width: 4
  - title: 'Group dora and issue metrics'
    visualization: ai_impact_table
    queryOverrides:
      namespace: group
      filters:
        includeMetrics:
          - deployment_frequency
          - deploys
    gridAttributes:
      yPos: 8
      xPos: 0
      height: 12
      width: 12
  - title: 'My dora performers scores'
    visualization: dora_performers_score
    queryOverrides:
      namespace: group/my-project
      filters:
        projectTopics:
          - ruby
          - javascript
    gridAttributes:
      yPos: 20
      xPos: 0
      height: 12
      width: 12
```

## Supported visualization filters

The filters subfield on the queryOverrides field can be used to customize the data displayed in a panel.

#### DevSecOps metrics comparison panel filters

Filters for the ai_impact_table visualization.

| Filter           | Description                                                                       | Supported values                          |
|------------------|-----------------------------------------------------------------------------------|-------------------------------------------|
| includeMetrics | Shows rows by metric ID in the table panel. Takes priority over excludeMetrics. | Any ID from available metrics. |
| excludeMetrics | Hides rows by metric ID from the table panel.                                     | Any ID from available metrics. |

#### DORA Performers score panel filters

Filters for the dora_performers_score visualization.

| Filter          | Description                                                                               | Supported values |
|-----------------|-------------------------------------------------------------------------------------------|------------------|
| projectTopics | Filters the projects shown based on their assigned topics | Any available group topic |

#### Additional panel filters (deprecated)

##### DORA chart filters

> [!warning]
> The dora_chart visualization was [deprecated](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/206417) in GitLab 18.5.

Filters for the dora_chart visualization.

| Filter   | Description                                  | Supported values |
|----------|----------------------------------------------|------------------|
| labels | Filters data by labels                       | Any available group label. Label filtering is supported by the following metrics: lead_time, cycle_time, issues, issues_completed, merge_request_throughput, median_time_to_merge. |
