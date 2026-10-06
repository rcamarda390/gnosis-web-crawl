---
title: "GitLab Duo and SDLC trends: Key metrics"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/analytics/duo_and_sdlc_trends
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use GitLab Duo and SDLC trends: Key metrics."
relates_to: ["gitlab-user-analytics-duo-and-sdlc-trends", "gitlab-user-analytics-duo-and-sdlc-trends-3"]
---

# GitLab Duo and SDLC trends

> Source: https://docs.gitlab.com/user/analytics/duo_and_sdlc_trends · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use GitLab Duo and SDLC trends: Key metrics.

## Key metrics

{{< history >}}

- GitLab Duo Chat usage metric [replaced](https://gitlab.com/gitlab-org/gitlab/-/issues/587301) with GitLab Duo Agentic Chat sessions in GitLab 18.10.
- Assigned GitLab Duo seat engagement metric [replaced](https://gitlab.com/gitlab-org/gitlab/-/work_items/587298) with GitLab Duo users in GitLab 18.10.
- GitLab Duo Code Suggestions usage metric [changed](https://gitlab.com/gitlab-org/gitlab/-/work_items/592813) from percentage rate to absolute user count in GitLab 18.10.
- Code Suggestions acceptance rate metric [replaced](https://gitlab.com/gitlab-org/gitlab/-/work_items/587300) with GitLab Duo agent/flow users in GitLab 18.11.
- Trend indicators [introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/590535) in GitLab 19.0.
- Code Suggestions users metric [replaced](https://gitlab.com/gitlab-org/gitlab/-/work_items/587299) with GitLab Duo power users in GitLab 19.0.
- Pipelines using GitLab Duo features metric [introduced](https://gitlab.com/gitlab-org/gitlab/-/work_items/587308) in GitLab 19.2.

{{< /history >}}

- **GitLab Duo users**: Number of users who used at least one GitLab Duo or GitLab Duo Agent Platform feature in the last 30 days.
- **GitLab Duo power users**: Number of users who used at least three GitLab Duo features in the last 30 days.
- **GitLab Duo agent/flow users**: Number of users who used at least one GitLab Duo agent or flow in the last 30 days.
- **GitLab Duo Agent chat sessions**: Number of chat sessions initiated in GitLab Duo Agent Platform in the last 30 days.
- **Pipelines using GitLab Duo features**: Percentage of CI/CD pipelines that used one or more GitLab Duo features during execution in the last 30 days.

## Metric trends

The **Metric trends** table displays metrics for the last six months, with monthly values, percentage changes in the past six months, and trend sparklines.

The metrics display a trend indicator showing the percentage change compared to the previous time period.
If no data is available for the previous time period, the percentage change displays **n/a**.

Values in green indicate positive changes, and values in red indicate negative changes.
The icons next to the values indicate upward trends {{< icon name="trend-up" >}} or downward trends {{< icon name="trend-down" >}}.

Upward trends are positive (green) for some metrics (like [deployment frequency](dora_metrics.md#deployment-frequency)), but negative (red) for others (like [mean time to merge](merge_request_analytics.md)).

## GitLab Duo usage metrics

{{< history >}}

- GitLab Duo Root Cause Analysis usage [introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/513252) in GitLab 18.1 [with a feature flag](../../administration/feature_flags/_index.md) named `duo_rca_usage_rate`. Disabled by default.
- GitLab Duo Root Cause Analysis usage [enabled on GitLab.com, GitLab Self-Managed, and GitLab Dedicated](https://gitlab.com/gitlab-org/gitlab/-/issues/543987) in GitLab 18.3.
- GitLab Duo Root Cause Analysis usage [generally available](https://gitlab.com/gitlab-org/gitlab/-/issues/556726) in GitLab 18.4. Feature flag `duo_rca_usage_rate` removed.
- GitLab Duo features usage [introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/207562) in GitLab 18.6.
- GitLab Duo Code Review requests and comments [introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/573979) in GitLab 18.7.
- GitLab Duo Agent Platform chats and flows [introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/583375) in GitLab 18.7.
- GitLab Duo Code Suggestions, Non-Agentic Chat, and Root Cause Analysis metrics [changed](https://gitlab.com/gitlab-org/gitlab/-/issues/589605) from percentage rates to absolute user counts in GitLab 18.10.

{{< /history >}}
