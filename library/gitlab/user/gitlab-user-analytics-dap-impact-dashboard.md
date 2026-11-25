---
title: "GitLab Duo Agent Platform Impact dashboard"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/analytics/dap_impact_dashboard
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab Duo Agent Platform Impact dashboard."
relates_to:
  - by-subject/gitlab/user/gitlab-user-analytics-dap-impact-dashboard-2.md
---

# GitLab Duo Agent Platform Impact dashboard

> Source: https://docs.gitlab.com/user/analytics/dap_impact_dashboard · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab Duo Agent Platform Impact dashboard.

- Tier: Premium, Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated
- Status: Beta

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/work_items/632113) in GitLab 19.5 [with a feature flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named dap_impact_v1. Disabled by default.
- [Enabled by default](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/268734) and introduced as a [beta](https://docs.gitlab.com/policy/development_stages_support.md#beta) on GitLab Self-Managed and GitLab Dedicated in GitLab 19.6.

This feature is in [beta](https://docs.gitlab.com/policy/development_stages_support.md#beta).
Share your feedback in [issue 632127](https://gitlab.com/gitlab-org/gitlab/-/work_items/632127).

The GitLab Duo Agent Platform Impact dashboard shows how your organization uses Agent Platform and what that usage costs.
The dashboard displays aggregated data from your groups and projects into metrics for user adoption and engagement,
work activity, and credit consumption.

Use this dashboard to:

- Measure the volume of Agent Platform workflows across your organization.
- Track credit consumption by model, flow type, and group or project.
- Monitor user adoption trends, including retention, churn, and activity tiers.
- Identify which projects and groups are most actively using Agent Platform.

## Overview

The Overview tab displays a high-level summary of Agent Platform usage for the selected scope and time period.

- Active projects: Number of projects with at least one Agent Platform session.
- Active users: Number of users with at least one Agent Platform session.
- Completed sessions: Number of created Agent Platform sessions that completed.
- Credits consumed: Number of credits consumed by Agent Platform sessions.
- Where credits went: Number of credits consumed by each Agent Platform flow type.

## Adoption

The Adoption tab displays metrics on how users are adopting Agent Platform features for the selected scope and time period.

The Users section displays the following metrics:

- Total users: Number of users with at least one Agent Platform session.
- New vs returning: Number and percentage of new and returning users with at least one Agent Platform session. Returning users are users who had an Agent Platform session in the previous period of the same length.
- Users by activity: Number of users by Agent Platform flow type. A user of multiple flow types counts in each category.

The Engagement section displays the following metrics:

- Multi-activity users: Number of users with sessions for multiple Agent Platform flow types.
- Abandonment: Number of users who were active on only one day in the previous period and did not return in the selected period.
- Sessions by tier and top capabilities: Number of sessions by user tier for the five most used Agent Platform capabilities.

The Adoption tiers section displays the following metrics:

- Users across tiers: Number of users with at least one Agent Platform session.
- Total sessions: Number of Agent Platform sessions across flow types and agents.
- Share of users vs share of sessions: Number of users and sessions by user tier.
- Session intensity by tier: Number of users and sessions by user tier.
- Group and project comparison: Number of users and used credits by group and project.
