---
title: "CI/CD analytics: CI/CD job performance metrics"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/analytics/ci_cd_analytics
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-12"
task: "Use CI/CD analytics: CI/CD job performance metrics."
relates_to:
  - by-subject/gitlab/user/gitlab-user-analytics-ci-cd-analytics.md
---

# CI/CD analytics

> Source: https://docs.gitlab.com/user/analytics/ci_cd_analytics · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use CI/CD analytics: CI/CD job performance metrics.

## CI/CD job performance metrics

- Tier: Premium, Ultimate
- Offering: GitLab.com
- Status: Limited availability

- [Introduced](https://gitlab.com/groups/gitlab-org/-/work_items/18548) in GitLab 18.9 as limited availability.

> [!note]
> Not available by default on GitLab Self-Managed or GitLab Dedicated.
> To view CI/CD job performance metrics on GitLab Self-Managed and GitLab Dedicated instances, you must configure [ClickHouse](https://docs.gitlab.com/integration/clickhouse.md).

CI/CD job performance trends enable developers to identify inefficient or problematic CI/CD jobs quickly. By including these capabilities
directly in the GitLab UI, developers have the context to pinpoint and fix CI/CD performance problems.

Job performance metrics let you identify bottlenecks, monitor job reliability, and focus optimization efforts on jobs with the highest
impact on overall pipeline duration.

The job performance section displays metrics for each job in your pipelines for the selected time period:

- Job name: Name of the CI/CD job.
- P50 duration (median): Typical execution time for this job. Half of job runs complete faster, half take longer.
- P95 duration: 95% of job runs complete within this time. Use this metric to identify outliers and worst-case scenarios.
- Failure rate: Percentage of job runs that failed. Higher rates indicate reliability issues and require investigation.

By default, the table sorts by mean duration (longest running jobs first). The table shows 10 jobs per page with pagination controls.
You can select any column header to sort by that metric, or use the search bar to find specific jobs by name.

## Related topics

- [Operations Dashboard](https://docs.gitlab.com/user/operations_dashboard/_index.md)
- [Environments Dashboard](https://docs.gitlab.com/ci/environments/environments_dashboard.md)
