---
title: "GitLab Duo and SDLC trends: View GitLab Duo and SDLC trends"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/analytics/duo_and_sdlc_trends
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use GitLab Duo and SDLC trends: View GitLab Duo and SDLC trends."
relates_to: ["gitlab-user-analytics-duo-and-sdlc-trends", "gitlab-user-analytics-duo-and-sdlc-trends-4"]
---

# GitLab Duo and SDLC trends

> Source: https://docs.gitlab.com/user/analytics/duo_and_sdlc_trends · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use GitLab Duo and SDLC trends: View GitLab Duo and SDLC trends.

## View GitLab Duo and SDLC trends

Prerequisites:

- You must have at least the Reporter role for the group.
- The group must be a top-level group.
- GitLab Duo Code Suggestions must be enabled.
- For GitLab Self-Managed, [ClickHouse for contribution analytics](../group/contribution_analytics/_index.md#contribution-analytics-with-clickhouse) must be configured.

1. In the top bar, select **Search or go to** and find your project or group.
1. In the left sidebar, select **Analyze** > **Analytics dashboards**.
1. Select **GitLab Duo and SDLC trends**.

To retrieve GitLab Duo and SDLC metrics, you can also use the `AiMetrics`, `AiUserMetrics`, and `AiUsageData` [GraphQL APIs](../../api/graphql/duo_and_sdlc_trends.md).

## Metric data availability

The following table displays the GitLab versions when usage data calculation started for GitLab Duo metrics:

| GitLab Duo metric | Data calculation start |
|--------|------------------------------|
| Code Suggestions usage | GitLab 16.11 |
| Root Cause Analysis usage | GitLab 18.0 |
| Code Review requests and comments | GitLab 18.3 |
| Agent Platform chats and flows | GitLab 18.7 |
