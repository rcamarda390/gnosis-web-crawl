---
title: "Analytics dashboards"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/analytics/analytics_dashboards
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Analytics dashboards."
relates_to:
---

# Analytics dashboards

> Source: https://docs.gitlab.com/user/analytics/analytics_dashboards · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Analytics dashboards.

- Tier: Premium, Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

- Introduced in GitLab 15.9 as an [experiment](https://docs.gitlab.com/policy/development_stages_support.md#experiment) feature [with a feature flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named combined_analytics_dashboards. Disabled by default.
- combined_analytics_dashboards [enabled](https://gitlab.com/gitlab-org/gitlab/-/issues/389067) by default in GitLab 16.11.
- combined_analytics_dashboards [removed](https://gitlab.com/gitlab-org/gitlab/-/issues/454350) in GitLab 17.1.
- filters configuration [introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/505317) in GitLab 17.9. Disabled by default.
- Inline visualizations configuration [introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/509111) in GitLab 17.9.
- [Moved](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/195086) from GitLab Ultimate to GitLab Premium in GitLab 18.2.

Analytics dashboards help you visualize collected data on built-in dashboards.

An enhanced dashboard experience is proposed in [epic 13801](https://gitlab.com/groups/gitlab-org/-/work_items/13801) and [epic 19430](https://gitlab.com/groups/gitlab-org/-/work_items/19430).

## Data sources

- Product analytics and custom visualization data sources [removed](https://gitlab.com/gitlab-org/gitlab/-/issues/497577) in GitLab 17.7.

A data source is a connection to a database or collection of data which can be used by your dashboard
filters and visualizations to query and retrieve results.

## Built-in dashboards

To help you get started with analytics, GitLab provides built-in dashboards with predefined visualizations.
These dashboards are labeled By GitLab.

The following built-in dashboards are available:

- [Value stream dashboard](by-subject/gitlab/user/gitlab-user-analytics-value-streams-dashboard.md) displays metrics related to DevOps performance, security exposure, and workstream optimization.
- [GitLab Duo and SDLC trends](by-subject/gitlab/user/gitlab-user-analytics-duo-and-sdlc-trends.md) displays the impact of AI tools on software development lifecycle (SDLC) metrics.
- [DORA Metrics Dashboard](by-subject/gitlab/user/gitlab-user-analytics-dora-metrics-charts.md) displays the evolution of each DORA metric over time.
- [Merge request analytics](by-subject/gitlab/user/gitlab-user-analytics-merge-request-analytics.md) displays metrics for merge request throughput and mean time to merge.

## View project dashboards

Prerequisites:

- You must have the Reporter, Developer, Maintainer, or Owner role for the project.

To view a list of dashboards for a project:

1. In the top bar, select Search or go to and find your project.
1. In the left sidebar, select Analyze > Analytics dashboards.
1. From the list of available dashboards, select the dashboard you want to view.

## View group dashboards

Prerequisites:

- You must have the Reporter, Developer, Maintainer, or Owner role for the group.

To view a list of dashboards for a group:

1. In the top bar, select Search or go to and find your group.
1. In the left sidebar, select Analyze > Analytics dashboards.
1. From the list of available dashboards, select the dashboard you want to view.
