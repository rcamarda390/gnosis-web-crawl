---
title: "Value stream dashboard: Dashboard metrics and drill-down reports (cont. 2)"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/analytics/value_streams_dashboard
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Value stream dashboard: Dashboard metrics and drill-down reports (cont. 2)."
relates_to:
  - by-subject/gitlab/user/gitlab-user-analytics-value-streams-dashboard.md
  - by-subject/gitlab/user/gitlab-user-analytics-value-streams-dashboard-6.md
---

# Value stream dashboard

> Source: https://docs.gitlab.com/user/analytics/value_streams_dashboard · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Value stream dashboard: Dashboard metrics and drill-down reports (cont. 2).

## Dashboard metrics and drill-down reports (cont. 2)

| Metric                            | Description                                                                                                          | Drill-down report | ID |
|-----------------------------------|----------------------------------------------------------------------------------------------------------------------| ----------------- | -- |
| Number of deploys                 | Total number of deploys to production.                                                                               | Merge request analytics | deploys |
| Merge request throughput          | The number of merge requests merged by month.                                                                        | Productivity analytics | merge_request_throughput |
| Median time to merge              | Median time between merge request created and merge request merged.                                                  | Productivity analytics | median_time_to_merge |
| Contributor count                 | Number of monthly unique users with contributions in the group.                                                      | Contribution analytics | contributor_count |
| Critical vulnerabilities over time | Critical vulnerabilities over time in project or group                                                               | Vulnerability report | vulnerability_critical |
| High vulnerabilities over time    | High vulnerabilities over time in project or group                                                                   | Vulnerability report | vulnerability_high |
| Total pipeline runs               | The total number of pipelines that have run in the selected time period.                                             | CI/CD analytics | pipeline_count |
| Pipeline median duration          | The median time it takes for pipelines to complete.                                                                  | CI/CD analytics | pipeline_duration_median |

## Dashboard metrics and drill-down reports (cont. 3)

| Metric                            | Description                                                                                                          | Drill-down report | ID |
|-----------------------------------|----------------------------------------------------------------------------------------------------------------------| ----------------- | -- |
| Pipeline success rate             | The percentage of pipelines that completed successfully.                                                             | CI/CD analytics | pipeline_success_rate |
| Pipeline failure rate             | The percentage of pipelines that failed.                                                                             | CI/CD analytics | pipeline_failed_rate |
| Feature usage                     | Number of contributors who used any GitLab Duo feature.                                                              |  | duo_used_count |
| Code Suggestions usage            | Number of users who used Code Suggestions.                                                                           |  | code_suggestions_users_count |
| Code Suggestions acceptance rate  | Code Suggestions accepted out of total Code Suggestions generated.                                                   |  | code_suggestions_acceptance_rate |
| Non-Agentic Chat usage          | Number of users who used Non-Agentic Chat.                                                                     |  | duo_chat_users_count |
| Root Cause Analysis usage         | Number of users who used Root Cause Analysis.                                                                        |  | duo_rca_users_count |

## Metrics with Jira

The following metrics do not depend on using Jira:

- DORA Deployment frequency
- DORA Lead time for changes
- Number of deploys
- Merge request throughput
- Median time to merge
- Vulnerabilities
