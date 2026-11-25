---
title: "Value stream dashboard"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/analytics/value_streams_dashboard
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Value stream dashboard."
relates_to:
  - by-subject/gitlab/user/gitlab-user-analytics-value-streams-dashboard-2.md
---

# Value stream dashboard

> Source: https://docs.gitlab.com/user/analytics/value_streams_dashboard · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Value stream dashboard.

- Tier: Premium, Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

- [Moved](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/195086) from GitLab Ultimate to GitLab Premium in GitLab 18.2.

The value stream dashboard is a customizable dashboard you can use to identify trends, patterns, and opportunities for digital transformation improvements.
The centralized UI in the value stream dashboard acts as the single source of truth (SSOT), where all stakeholders can access and view the same set of metrics that are relevant to the organization.
The value stream dashboard includes panels that visualize the following metrics:

- [DORA metrics](by-subject/gitlab/user/gitlab-user-analytics-dora-metrics.md)
- [Value Stream Analytics (VSA) - flow metrics](by-subject/gitlab/user/gitlab-user-group-value-stream-analytics.md)
- [Vulnerabilities](https://docs.gitlab.com/user/application_security/vulnerability_report/_index.md)
- GitLab Duo Code Suggestions

With the value stream dashboard, you can:

- Track and compare the metrics listed previously over a period of time.
- Identify downward trends early on.
- Understand security exposure.
- Drill down into individual projects or metrics to take actions for improvement.
- Understand the impact of adding AI to the software development lifecycle (SDLC) and demonstrate the return on investment (ROI) of investments in GitLab Duo.

For a click-through demo, see [the Value Stream Management product tour](https://gitlab.navattic.com/vsm).

To view the value stream dashboard as an analytics dashboard for a group:

1. In the top bar, select Search or go to and find your group.
1. In the left sidebar, select Analyze > Analytics dashboards.
1. From the list of available dashboards, select Value stream dashboard.

> [!note]
> Data displayed on the value stream dashboard is continuously collected in the backend.
> If you upgrade to the Ultimate tier, you get access to historical data, and can view metrics about past GitLab usage and performance.

## Panels

The value stream dashboard panels have a default configuration, but you can also customize the dashboard panels.

## Overview

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/439699) in GitLab 16.7 [with a feature flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named group_analytics_dashboard_dynamic_vsd. Disabled by default.
- [Generally available](https://gitlab.com/gitlab-org/gitlab/-/issues/432185) in GitLab 17.0.
- Feature flag group_analytics_dashboard_dynamic_vsd [removed](https://gitlab.com/gitlab-org/gitlab/-/issues/441206) in GitLab 17.0.

The Overview provides a holistic view of top-level namespace activity by visualizing key DevOps metrics:

- A namespace metadata panel that shows the namespace name, type, and visibility.
- A row of single-stat panels that display usage counts.

The following table displays the available usage counts for resources in group and project namespaces:

| Usage count    | Visualization          | Group       | Project     |
|----------------|------------------------|-------------|-------------|
| Subgroups | groups_count | Yes | No |
| Projects | projects_count | Yes | No |
| Users | users_count | Yes | No |
| Issues | issues_count | Yes | Yes |
| Merge requests | merge_requests_count | Yes | Yes |
| Pipelines | pipelines_count | Yes | Yes |

Data displayed in the Overview is collected by batch processing. GitLab stores record counts for each subgroup in the database, then aggregates the record counts to provide metrics for the top-level group.
Data is aggregated monthly, around the end of the month, on a best-effort basis depending on the load on GitLab systems.

For more information, see [epic 10417](https://gitlab.com/groups/gitlab-org/-/epics/10417#iterations-path).
