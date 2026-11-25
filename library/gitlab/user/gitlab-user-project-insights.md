---
title: "Insights"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/insights
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Insights."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-insights-2.md
---

# Insights

> Source: https://docs.gitlab.com/user/project/insights · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Insights.

- Tier: Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

Insights are interactive bar charts that display the number of items (for example, bugs created) per month.

Configure insights and create custom reports for your projects and groups to explore data such as:

- Issues created and closed during a specified period.
- Average time for merge requests to be merged.
- Triage hygiene.

## View insights

Prerequisites:

- For project insights, you must have access to the project and permission to view information about its merge requests and issues.
- For group insights, you must have permission to view the group.

To view insights for a project or group:

1. In the top bar, select Search or go to and find your project or group.
1. In the left sidebar, select Analyze > Insights.
1. To view a report, from the Select report dropdown list, select the report you want to view.
   To view annotations, hover over each bar in the chart.
1. Optional. Filter the results:
   - To display data only from a subset of the 90-day range, select the pause icons and slide them along the horizontal axis.
   - To exclude a dimension from the chart, from the legend below the chart, select the name of the dimension.

## Drill down on charts

You can drill down into the data of all charts whose query.data_source is issuables.

To view a drill-down report of the data for a specific priority or severity in a month:

- On the chart, select the bar stack you want to drill down on.

## Create a report deep link

You can direct users to a specific report in insights by using the deep-linked URL.

To create a deep link, append the report key to the end of the insights report URL.
For example, a GitLab report with the key bugsCharts has the deep link URL https://gitlab.com/gitlab-org/gitlab/insights/#/bugsCharts.

## Rate limit

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/267890) in GitLab 19.6.

Each chart in a report loads its data with a separate request.
On GitLab.com, GitLab limits these requests to 60 every minute for each user in each group or project.
For unauthenticated users, the limit applies to each IP address.
When you reach the limit, the chart displays an error. Try again after a minute.

On GitLab Self-Managed and GitLab Dedicated, this limit is off by default.
Administrators can turn it on with the insights_query_limit
[application setting](https://docs.gitlab.com/api/settings.md).

## Default file

GitLab reads insights from the
[default configuration file](https://gitlab.com/gitlab-org/gitlab/-/blob/master/ee/fixtures/insights/default.yml).

Project insights are configured with the .gitlab/insights.yml file in the project. If a project doesn't have a configuration file, it uses the group configuration.

The .gitlab/insights.yml file is a YAML file where you define:

- The structure and order of charts in a report.
- The style of charts displayed in the report of your project or group.

In the .gitlab/insights.yml file:

- Configuration parameters define the chart behavior.
- Each report has a unique key and a collection of charts to fetch and display.
- Each chart definition is made up of a hash composed of key-value pairs.

#### Example

The following example shows a single definition that displays a report with one chart:

```yaml
bugsCharts:
  title: "Charts for bugs"
  charts:
    - title: "Monthly bugs created"
      description: "Open bugs created per month"
      type: bar
      query:
        data_source: issuables
        params:
          issuable_type: issue
          issuable_state: opened
          filter_labels:
            - bug
          group_by: month
          period_limit: 24
```

The following example shows a complete configuration for a .gitlab/insights.yml file that displays three charts:
