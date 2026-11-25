---
title: "Analyze GitLab usage"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/analytics
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Analyze GitLab usage."
relates_to:
  - by-subject/gitlab/user/gitlab-user-analytics-2.md
---

# Analyze GitLab usage

> Source: https://docs.gitlab.com/user/analytics · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Analyze GitLab usage.

- Tier: Free, Premium, Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

GitLab provides analytics features that give you insights into your software development lifecycle.
Use these features to track productivity, code quality, deployment performance, and security.
Analytics features are available for instances, groups, and [projects](by-subject/gitlab/user/gitlab-user-project-settings.md),
and require different [roles and permissions](https://docs.gitlab.com/permissions.md#project-analytics).
This way, you can analyze data at the scale that matters to your team.

## End-to-end insight & visibility analytics

Use these features to gain insights into your overall software development lifecycle.

| Feature | Description | Project-level | Group-level | Instance-level |
| ------- | ----------- | ------------- | ----------- | -------------- |
| [Value stream dashboard](by-subject/gitlab/user/gitlab-user-analytics-value-streams-dashboard.md) | Insights into DevSecOps trends, patterns, and opportunities for digital transformation improvements. | Yes | Yes | No |
| [Value Stream Management Analytics](by-subject/gitlab/user/gitlab-user-group-value-stream-analytics.md) | Insights into time-to-value through customizable stages. | Yes | Yes | No |
| DevOps adoption [by group](by-subject/gitlab/user/gitlab-user-group-devops-adoption.md) and [by instance](https://docs.gitlab.com/administration/analytics/devops_adoption.md) | Organization's maturity in DevOps adoption, with feature adoption over time and feature distribution by group. | No | Yes | Yes |
| [Usage trends](https://docs.gitlab.com/administration/analytics/usage_trends.md) | Overview of instance data and changes in data volume over time. | No | No | Yes |
| [Insights](by-subject/gitlab/user/gitlab-user-project-insights.md) | Customizable reports to explore issues, merged merge requests, and triage hygiene. | Yes | Yes | No |
| [Analytics dashboards](by-subject/gitlab/user/gitlab-user-analytics-analytics-dashboards.md) | Built-in and customizable dashboards to visualize collected data. | Yes | Yes | No |

## Productivity analytics

Use these features to gain insights into the productivity of your team on issues and merge requests.

| Feature | Description | Project-level | Group-level | Instance-level |
| ------- | ----------- | ------------- | ----------- | -------------- |
| [Issue analytics](by-subject/gitlab/user/gitlab-user-group-issues-analytics.md) | Visualization of issues created each month. | Yes | Yes | No |
| [Merge request analytics](by-subject/gitlab/user/gitlab-user-analytics-merge-request-analytics.md) | Overview of merge requests, with mean time to merge, throughput, and activity details. | Yes | No | No |
| [Productivity analytics](by-subject/gitlab/user/gitlab-user-analytics-productivity-analytics.md) | Merge request lifecycle, filterable down to author level. | No | Yes | No |
| [Code review analytics](by-subject/gitlab/user/gitlab-user-analytics-code-review-analytics.md) | Open merge requests with information about merge request activity. | Yes | No | No |

## Developer analytics

Use these features to gain insights into developer productivity and code coverage.

| Feature | Description | Project-level | Group-level | Instance-level |
| ------- | ----------- | ------------- | ----------- | -------------- |
| [Contribution analytics](by-subject/gitlab/user/gitlab-user-group-contribution-analytics.md) | Overview of [contribution events](https://docs.gitlab.com/profile/contributions_calendar.md) made by group members, with bar chart of push events, merge requests, and issues. | No | Yes | No |
| [Contributor analytics](by-subject/gitlab/user/gitlab-user-analytics-contributor-analytics.md) | Overview of commits made by project members, with line chart of number of commits. | Yes | No | No |
| [Repository analytics](by-subject/gitlab/user/gitlab-user-group-repositories-analytics.md) | Programming languages used in the repository and code coverage statistics. | Yes | Yes | No |

## CI/CD analytics

Use these features to gain insights into CI/CD performance.

| Feature | Description | Project-level | Group-level | Instance-level |
| ------- | ----------- | ------------- | ----------- | -------------- |
| [CI/CD analytics](by-subject/gitlab/user/gitlab-user-analytics-ci-cd-analytics.md) | Pipeline duration and successes or failures. | Yes | No | No |
| [DORA metrics](by-subject/gitlab/user/gitlab-user-analytics-dora-metrics.md) | DORA metrics over time. | Yes | Yes | No |
