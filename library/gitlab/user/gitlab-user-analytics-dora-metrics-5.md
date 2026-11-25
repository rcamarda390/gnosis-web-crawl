---
title: "DevOps Research and Assessment (DORA) metrics: Analytics features"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/analytics/dora_metrics
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use DevOps Research and Assessment (DORA) metrics: Analytics features."
relates_to:
  - by-subject/gitlab/user/gitlab-user-analytics-dora-metrics.md
  - by-subject/gitlab/user/gitlab-user-analytics-dora-metrics-4.md
---

# DevOps Research and Assessment (DORA) metrics

> Source: https://docs.gitlab.com/user/analytics/dora_metrics · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use DevOps Research and Assessment (DORA) metrics: Analytics features.

## Analytics features

DORA metrics are displayed in the following analytics features:

- [Value stream dashboard](by-subject/gitlab/user/gitlab-user-analytics-value-streams-dashboard.md) includes the [DORA metrics comparison panel](by-subject/gitlab/user/gitlab-user-analytics-value-streams-dashboard.md) and [DORA Performers score panel](by-subject/gitlab/user/gitlab-user-analytics-value-streams-dashboard.md).
- [CI/CD analytics charts](by-subject/gitlab/user/gitlab-user-analytics-ci-cd-analytics.md) show the history of DORA metrics over time.
- [Insights reports](by-subject/gitlab/user/gitlab-user-project-insights.md) provide the option to create custom charts with [DORA query parameters](by-subject/gitlab/user/gitlab-user-project-insights.md).
- [GraphQL API](https://docs.gitlab.com/api/graphql/reference/_index.md) (with the interactive [GraphQL explorer](https://docs.gitlab.com/api/graphql/_index.md#interactive-graphql-explorer)) and [REST API](https://docs.gitlab.com/api/dora/metrics.md) support the retrieval of metrics data.

## Project and group availability

The following table provides an overview of the DORA metrics' availability in projects and groups.

| Metric                    | Level             | Comments |
|---------------------------|-------------------|----------|
| deployment_frequency    | Project           | Unit in deployment count. |
| deployment_frequency    | Group             | Unit in deployment count. Aggregation method is average.  |
| lead_time_for_changes   | Project           | Unit in seconds. Aggregation method is median. |
| lead_time_for_changes   | Group             | Unit in seconds. Aggregation method is median. |
| time_to_restore_service | Project and group | Unit in days. Aggregation method is median. |
| change_failure_rate     | Project and group | Percentage of deployments. |

## Data aggregation

The following table provides an overview of the DORA metrics' data aggregation in different charts.

| Metric name | Measured values | Data aggregation in the [value stream dashboard](by-subject/gitlab/user/gitlab-user-analytics-value-streams-dashboard.md) | Data aggregation in [CI/CD analytics charts](by-subject/gitlab/user/gitlab-user-analytics-ci-cd-analytics.md) | Data aggregation in [Custom insights reporting](by-subject/gitlab/user/gitlab-user-project-insights.md) |
|---------------------------|-------------------|-----------------------------------------------------|------------------------|----------|
| Deployment frequency | Number of successful deployments | daily average per month | daily average | day (default) or month |
| Lead time for changes | Number of seconds to successfully deliver a commit into production | daily median per month | median time |  day (default) or month |
| Time to restore service | Number of seconds an incident was open for           | daily median per month | daily median | day (default) or month |
| Change failure rate | percentage of deployments that cause an incident in production | daily median per month | percentage of failed deployments | day (default) or month |
