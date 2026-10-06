---
title: "Value Streams Dashboard: Projects by DORA metric"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/analytics/value_streams_dashboard
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Value Streams Dashboard: Projects by DORA metric."
relates_to: ["gitlab-user-analytics-value-streams-dashboard", "gitlab-user-analytics-value-streams-dashboard-2", "gitlab-user-analytics-value-streams-dashboard-4"]
---

# Value Streams Dashboard

> Source: https://docs.gitlab.com/user/analytics/value_streams_dashboard · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Value Streams Dashboard: Projects by DORA metric.

## Projects by DORA metric

{{< details >}}

- Tier: Ultimate

{{< /details >}}

{{< history >}}

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/408516) in GitLab 17.7.

{{< /history >}}

The **Projects by DORA metric** panel is a group-level table that lists the status of the organization's DevOps performance levels across projects.

The table lists all projects with their DORA metrics, aggregating data from child projects in groups and subgroups.
The metrics are aggregated for the last full calendar month.

You can sort the projects by metric values, helping you identify high, medium, and low-performing projects.
For further investigation, you can select a project name to drill down into that project's page.

![A table with DORA metrics for different projects](img/vsd_projects_dora_metrics_v17_7.png)

## Enable or disable overview background aggregation

{{< details >}}

- Tier: Ultimate
- Offering: GitLab Self-Managed, GitLab Dedicated

{{< /details >}}

To enable or disable the overview count aggregation for the Value Streams Dashboard:

1. In the top bar, select **Search or go to** and find your group.
   This group must be at the top level.
1. In the left sidebar, select **Settings** > **Analytics**.
1. In **Value Streams Dashboard**, select or clear the **Enable overview background aggregation for Value Streams Dashboard** checkbox.

To retrieve aggregated usage counts in the group, use the [GraphQL API](../../api/graphql/reference/_index.md#groupvaluestreamdashboardusageoverview).

## View the Value Streams Dashboard

Prerequisites:

- You must have the Reporter, Developer, Maintainer, or Owner role for the group or project.
- Overview background aggregation must be enabled.
- To view the contributor count metric in the comparison panel, you must [set up ClickHouse](../../integration/clickhouse.md).
- To track deployment to production, the group or project must have an environment in the [production deployment tier](../../ci/environments/_index.md#deployment-tier-of-environments).
- To measure the cycle time, [issues must be crosslinked from commit messages](../project/issues/crosslinking_issues.md#from-commit-messages).

## For groups

To view the Value Streams Dashboard for a group:

- From Analytics Dashboards:
  1. In the top bar, select **Search or go to** and find your group.
  1. Select **Analyze** > **Analytics Dashboards**.
- From Value Stream Analytics:
  1. In the top bar, select **Search or go to** and find your project or group.
  1. Select **Analyze** > **Value stream analytics**.
  1. Below the **Filter results** text box, in the **Lifecycle metrics** row, select **Value Streams Dashboard / DORA**.
  1. Optional. To open the new page, append this path `/analytics/dashboards/value_streams_dashboard` to the group URL (for example, `https://gitlab.com/groups/gitlab-org/-/analytics/dashboards/value_streams_dashboard`).

## For projects

{{< history >}}

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/137483) in GitLab 16.7 [with a feature flag](../../administration/feature_flags/_index.md) named `project_analytics_dashboard_dynamic_vsd`. Disabled by default.
- Feature flag `project_analytics_dashboard_dynamic_vsd` [removed](https://gitlab.com/gitlab-org/gitlab/-/issues/441207) in GitLab 17.5.

{{< /history >}}

To view the Value Streams Dashboard as an analytics dashboard for a project:

1. In the top bar, select **Search or go to** and find your project.
1. In the left sidebar, select **Analyze** > **Analytics dashboards**.
1. From the list of available dashboards, select **Value Streams Dashboard**.
