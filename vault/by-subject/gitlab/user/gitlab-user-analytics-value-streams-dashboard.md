---
title: "Value Streams Dashboard"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/analytics/value_streams_dashboard
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Value Streams Dashboard."
relates_to: ["gitlab-user-analytics-value-streams-dashboard-2"]
---

# Value Streams Dashboard

> Source: https://docs.gitlab.com/user/analytics/value_streams_dashboard · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Value Streams Dashboard.

{{< details >}}

- Tier: Premium, Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

{{< /details >}}

{{< history >}}

- [Moved](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/195086) from GitLab Ultimate to GitLab Premium in 18.2.

{{< /history >}}

The Value Streams Dashboard is a customizable dashboard you can use to identify trends, patterns, and opportunities for digital transformation improvements.
The centralized UI in the Value Streams Dashboard acts as the single source of truth (SSOT), where all stakeholders can access and view the same set of metrics that are relevant to the organization.
The Value Streams Dashboard includes panels that visualize the following metrics:

- [DORA metrics](dora_metrics.md)
- [Value Stream Analytics (VSA) - flow metrics](../group/value_stream_analytics/_index.md)
- [Vulnerabilities](../application_security/vulnerability_report/_index.md)
- GitLab Duo Code Suggestions

With the Value Streams Dashboard, you can:

- Track and compare the metrics listed previously over a period of time.
- Identify downward trends early on.
- Understand security exposure.
- Drill down into individual projects or metrics to take actions for improvement.
- Understand the impact of adding AI to the software development lifecycle (SDLC) and demonstrate the return on investment (ROI) of investments in GitLab Duo.

For a click-through demo, see [the Value Stream Management product tour](https://gitlab.navattic.com/vsm).

To view the Value Streams Dashboard as an analytics dashboard for a group:

1. In the top bar, select **Search or go to** and find your group.
1. In the left sidebar, select **Analyze** > **Analytics dashboards**.
1. From the list of available dashboards, select **Value Streams Dashboard**.

## Value Streams Dashboard (continued 1)

> [!note]
> Data displayed on the Value Streams Dashboard is continuously collected in the backend.
> If you upgrade to the Ultimate tier, you get access to historical data, and can view metrics about past GitLab usage and performance.

## Panels

The Value Streams Dashboard panels have a default configuration, but you can also customize the dashboard panels.

## Overview

{{< history >}}

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/439699) in GitLab 16.7 [with a feature flag](../../administration/feature_flags/_index.md) named `group_analytics_dashboard_dynamic_vsd`. Disabled by default.
- [Generally available](https://gitlab.com/gitlab-org/gitlab/-/issues/432185) in GitLab 17.0.
- Feature flag `group_analytics_dashboard_dynamic_vsd` [removed](https://gitlab.com/gitlab-org/gitlab/-/issues/441206) in GitLab 17.0.

{{< /history >}}

The Overview provides a holistic view of top-level namespace activity by visualizing key DevOps metrics:

- A namespace metadata panel that shows the namespace name, type, and visibility.
- A row of single-stat panels that display usage counts.

The following table displays the available usage counts for resources in group and project namespaces:

| Usage count    | Visualization          | Group       | Project     |
|----------------|------------------------|-------------|-------------|
| Subgroups      | `groups_count`         | {{< yes >}} | {{< no >}}  |
| Projects       | `projects_count`       | {{< yes >}} | {{< no >}}  |
| Users          | `users_count`          | {{< yes >}} | {{< no >}}  |
| Issues         | `issues_count`         | {{< yes >}} | {{< yes >}} |
| Merge requests | `merge_requests_count` | {{< yes >}} | {{< yes >}} |
| Pipelines      | `pipelines_count`      | {{< yes >}} | {{< yes >}} |

Data displayed in the Overview is collected by batch processing. GitLab stores record counts for each subgroup in the database, then aggregates the record counts to provide metrics for the top-level group.
Data is aggregated monthly, around the end of the month, on a best-effort basis depending on the load on GitLab systems.

For more information, see [epic 10417](https://gitlab.com/groups/gitlab-org/-/epics/10417#iterations-path).
