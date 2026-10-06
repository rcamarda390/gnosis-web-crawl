---
title: "Merge request analytics"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/analytics/merge_request_analytics
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Merge request analytics."
relates_to: []
---

# Merge request analytics

> Source: https://docs.gitlab.com/user/analytics/merge_request_analytics · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Merge request analytics.

{{< details >}}

- Tier: Premium, Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

{{< /details >}}

Merge request analytics provide DevOps managers with valuable insights into their team's code review and merging workflows.
Based on the detailed metrics and trends related to merge requests, organizations can monitor and optimize their development processes.

Use merge request analytics to view:

- The number of merge requests your organization merged per month.
- The average time between merge request creation and merge event.
- Information about each merged merge request (such as milestone, commits, line changes, and assignees).

You can use merge request analytics to identify:

- Low or high productivity months.
- The efficiency and productivity of your merge request and code review processes.

These insights can help you make data-driven decisions like:

- Resource allocation: Address low productivity periods by reallocating resources or adjusting timelines.
- Performance benchmarking: Highlight high-performing teams and share best practices.
- Milestone planning: Adjust timelines based on historical merging trends.
- Process optimization: Identify and resolve bottlenecks in code review and merging workflows.

## View merge request analytics

Prerequisites:

- You must have the Reporter, Developer, Maintainer, or Owner role.

To view merge request analytics:

1. In the top bar, select **Search or go to** and find your project.
1. In the left sidebar, select **Analyze** > **Analytics dashboards**.
1. Select **Merge request analytics**.

![Merge request analytics chart](img/mr_analytics_chart_v17_7.png)

## View the number of merge requests in a date range

To view the number of merge requests merged during a specific date range:

1. In the top bar, select **Search or go to** and find your project.
1. In the left sidebar, select **Analyze** > **Analytics dashboards**.
1. Select **Merge request analytics**.
1. Optional. Filter results:
   1. Select the filter bar.
   1. Select a parameter.
   1. Select a value or enter text to refine the results.
   1. To adjust the date range, from the dropdown list, select an option. Default is **Last 365 days**.

The **Throughput** chart shows issues closed or merge requests merged (not closed) over a period of
time.

The table shows up to 20 merge requests per page, and includes
the following information about each merge request:

- Merge request name
- Date merged
- Time to merge
- Milestone
- Commits
- Pipelines
- Line changes
- Assignees

## View average time between merge request creation and merge

The number in **Mean time to merge** shows the average time between when a merge request is
created and when it's merged. Closed and not yet merged merge requests are not included.

To view **Mean time to merge**:

1. In the top bar, select **Search or go to** and find your project.
1. In the left sidebar, select **Analyze** > **Analytics dashboards**.
1. Select **Merge request analytics**. The **Mean time to merge** number
   is displayed on the dashboard.
