---
title: "Value Streams Dashboard: Supported visualization filters (cont. 1)"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/analytics/value_streams_dashboard
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Value Streams Dashboard: Supported visualization filters (cont. 1)."
relates_to: ["gitlab-user-analytics-value-streams-dashboard", "gitlab-user-analytics-value-streams-dashboard-5", "gitlab-user-analytics-value-streams-dashboard-7"]
---

# Value Streams Dashboard

> Source: https://docs.gitlab.com/user/analytics/value_streams_dashboard · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Value Streams Dashboard: Supported visualization filters (cont. 1).

## Supported visualization filters (cont. 1)

| Filter   | Description                                  | Supported values |
|----------|----------------------------------------------|------------------|
| `labels` | Filters data by labels                       | Any available group label. Label filtering is supported by the following metrics: `lead_time`, `cycle_time`, `issues`, `issues_completed`, `merge_request_throughput`, `median_time_to_merge`. |

##### Usage overview filters

> [!warning]
> The `usage_overview` visualization was [deprecated](https://gitlab.com/gitlab-org/gitlab/-/work_items/594892) in GitLab 19.2. Use the `namespace_metadata` visualization and usage count single stats instead.

Filters for the `usage_overview` visualization.

For group and subgroup namespaces:

| Filter    | Description                                                    | Supported values |
|-----------|----------------------------------------------------------------|------------------|
| `include` | Limits the metrics returned, by default displays all available | `groups`, `projects`, `issues`, `merge_requests`, `pipelines`, `users` |

For project namespaces:

| Filter    | Description                                                    | Supported values |
|-----------|----------------------------------------------------------------|------------------|
| `include` | Limits the metrics returned, by default displays all available | `issues`, `merge_requests`, `pipelines` |

## Dashboard metrics and drill-down reports

{{< history >}}

- Code Suggestions, Non-Agentic Chat, and Root Cause Analysis usage metrics [updated](https://gitlab.com/gitlab-org/gitlab/-/issues/589605) to display absolute user counts instead of percentage rates in GitLab 18.10.

{{< /history >}}

The following table provides an overview of the metrics available in the Value Streams Dashboard,
along with their descriptions and the name of the drill-down report where they are displayed.

## Dashboard metrics and drill-down reports (cont. 1)

| Metric                            | Description                                                                                                          | Drill-down report | ID |
|-----------------------------------|----------------------------------------------------------------------------------------------------------------------| ----------------- | -- |
| Deployment frequency              | Average number of deployments to production per day. This metric measures how often value is delivered to end users. | **Deployment frequency** tab | `deployment_frequency` |
| Lead time for changes             | The time to successfully deliver a commit into production. This metric reflects the efficiency of CI/CD pipelines.   | **Lead time** tab | `lead_time_for_changes` |
| Time to restore service           | The time it takes an organization to recover from a failure in production.                                           | **Time to restore service** tab | `time_to_restore_service` |
| Change failure rate               | Percentage of deployments that cause an incident in production.                                                      | **Change failure rate** tab | `change_failure_rate` |
| Lead time                         | Median time from issue created to issue closed.                                                                      | Value Stream Analytics | `lead_time` |
| Cycle time                        | Median time from the earliest commit of a linked issue's merge request to when that issue is closed.                 | **Lifecycle metrics** section in Value Stream Analytics | `cycle_time` |
| Issues created                    | Number of new issues created.                                                                                        | Issue analytics | `issues` |
