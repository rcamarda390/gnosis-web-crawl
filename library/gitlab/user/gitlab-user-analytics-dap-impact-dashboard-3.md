---
title: "GitLab Duo Agent Platform Impact dashboard: Work (cont. 2)"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/analytics/dap_impact_dashboard
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab Duo Agent Platform Impact dashboard: Work (cont. 2)."
relates_to:
  - by-subject/gitlab/user/gitlab-user-analytics-dap-impact-dashboard.md
  - by-subject/gitlab/user/gitlab-user-analytics-dap-impact-dashboard-2.md
---

# GitLab Duo Agent Platform Impact dashboard

> Source: https://docs.gitlab.com/user/analytics/dap_impact_dashboard · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab Duo Agent Platform Impact dashboard: Work (cont. 2).

## Work (cont. 2)

  - no_activity: The session was stopped by the stuck-session cleanup.
  - no_status_reported: The CI workload ended without reporting a final status.
  - job_failed: A CI job did not succeed.
  - workload_not_created: The CI workload for the session could not be created.
  - preconditions_not_met: No eligible runner was available for the session.
    Before GitLab 19.6, this reason was also recorded when the namespace had no compute minutes left.
  - compute_minutes_used_up: No runner was available because the namespace has no compute minutes left.
  - could_not_prepare_session: GitLab could not prepare the session.
  - start_failed: The session could not start.
  - api_reported: The agent reported an error.
  - token_rejected: The GitLab Duo Workflow Service rejected the session's token and did not run the session.
  - tool_rules_unavailable: The GitLab Duo Workflow Service could not load the tool rules for the session and did not run the session.
  - Unknown: No reason was recorded. This mostly affects sessions that failed before reasons were recorded.

- Agentic Fix Pipeline sessions: Number of sessions of the Fix Pipeline flow.
- Suggestions posted: Number of fix suggestions posted by GitLab Duo on failed pipelines.
- Suggestions applied: Number of applied fix suggestions posted by GitLab Duo on failed pipelines.
- Agentic Fix Pipeline suggestions over time: Number of fix suggestions posted by GitLab Duo and applied on failed pipelines over the selected period.
- Agentic SAST sessions: Number of sessions of the Agentic SAST flow.
- MRs created after finding vulnerability: Number of merge requests created by Resolve SAST Vulnerability sessions.
- Agentic SAST sessions over time: Number of SAST flow sessions created and merge requests created in the sessions.

## Spend

The Spend tab displays metrics on how much Agent Platform features are being used for the selected scope and time period.

- Credits by model, by capability: Number of credits used by different models, stacked by Agent Platform capability.
- Credits: Total number of credits consumed.
- Chat: Number of credits consumed by Chat sessions.
- Credits over time: Number of credits used over time, stacked by capability.

> [!note]
> On GitLab Self-Managed, credit data syncs every six hours and requires a paid license.
> The first sync imports up to 90 days of credit data. On larger instances, the first sync
> can take several runs to complete.

## View the dashboard

Prerequisites:

- The Owner role for the group to view credit usage data.
- For GitLab Self-Managed, [ClickHouse must be configured](https://docs.gitlab.com/integration/clickhouse.md)
  and Siphon replication must be enabled.

1. In the top bar, select Search or go to > Explore.
1. In the left sidebar, select GitLab Intelligence.
1. Select DAP Impact.
1. Select the tabs to view the different metrics.
1. Optional. By default the dashboard displays metrics for the top-level group in the last 30 days.
   You can filter the results:

   - To view metrics for specific groups or projects, in the respective tab, from the Scope dropdown list, select the groups or projects you want to view.
   - To view metrics for a different time period, in the respective tab, from the Period dropdown list, select the period you want to view.
   - To reset the selected scope and period, select Reset.

1. To analyze the displayed metrics with GitLab Duo, select Analyze with Duo.

   GitLab Duo Chat opens with the [Data Analyst Agent](https://docs.gitlab.com/user/analytics/data_analyst.md), which reads the dashboard data.
   The agent must be [turned on](https://docs.gitlab.com/user/duo_agent_platform/agents/foundational_agents/_index.md#turn-foundational-agents-on-or-off)
   for your [default GitLab Duo namespace](https://docs.gitlab.com/user/profile/preferences.md#set-a-default-gitlab-duo-namespace).
   If the agent is turned off, Chat can't analyze the dashboard and displays a warning.
