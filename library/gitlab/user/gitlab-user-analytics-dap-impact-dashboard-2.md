---
title: "GitLab Duo Agent Platform Impact dashboard: Work"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/analytics/dap_impact_dashboard
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab Duo Agent Platform Impact dashboard: Work."
relates_to:
  - by-subject/gitlab/user/gitlab-user-analytics-dap-impact-dashboard.md
  - by-subject/gitlab/user/gitlab-user-analytics-dap-impact-dashboard-3.md
---

# GitLab Duo Agent Platform Impact dashboard

> Source: https://docs.gitlab.com/user/analytics/dap_impact_dashboard · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab Duo Agent Platform Impact dashboard: Work.

## Work

The Work tab displays metrics on how Agent Platform features are being used for the selected scope and time period.

The Activity summary section displays the following metrics:

- Sessions: Total number of Agent Platform sessions.
- Sessions by activity: Number of Agent Platform sessions by activity.
- Sessions over time: Number of Agent Platform sessions created, stacked by flow type.

The MR cycle time section displays the following metrics:

- Cycle time: Duo-created: Median and 75th percentile time in days from open to merged for merge requests created by GitLab Duo. Includes the number of merged merge requests.
- Cycle time: all other: Median and 75th percentile time in days from open to merged for merge requests that were not created by GitLab Duo and have human authors. Includes the number of merged merge requests.

A merge request is created by GitLab Duo when an Agent Platform session records that it opened the merge request,
whoever the author is. A merge request that a session was started from, for example to review it, counts as not created by GitLab Duo.

The all other metrics exclude merge requests by bots, service accounts, and other non-human users,
so they compare GitLab Duo with work done by people.

The Merge request volume section displays the following metrics:

- Opened by Duo: Number of merge requests created by GitLab Duo.
- Merged: Duo-created: Number of merged merge requests created by GitLab Duo.
- Merged: all other: Number of merged merge requests that were not created by GitLab Duo and have human authors.
- Duo created merge requests by status: Number of merge requests created by GitLab Duo with current status over the selected period.

The Capability outcomes section displays the following metrics:

## Work (cont. 1)

- Agentic Code Review sessions: Number of sessions of the Code Review flow.
- Reviews requested: Number of reviews requested to Code Review.
- Reviews published: Number of reviews published by Code Review.
- With comments: Number of reviews published by Code Review with at least one comment.
- Without comments: Number of reviews published by Code Review with no comment.
- Agentic Code Review outcomes over time: Number of reviews requested to and published by Code Review with and without comments over the selected period.
- Agentic Developer sessions: Number of sessions of the Developer flow.
- Completed: Number of completed sessions of the Developer flow.
- Paused: Number of paused sessions of the Developer flow.
- Canceled: Number of canceled sessions of the Developer flow.
- Failed: Number of failed sessions of the Developer flow.
- Agentic Developer sessions over time: Number of completed, paused, canceled, and failed sessions of the Developer flow over the selected period.
- Failed by reason: Number of failed sessions of the Developer flow, grouped by the reason recorded when the session failed:
